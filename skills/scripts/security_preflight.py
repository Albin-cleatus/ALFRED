#!/usr/bin/env python3
"""Best-effort local preflight for the Agensi eight-point security review.

This is not Agensi's scanner and cannot certify a package as safe.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
import zipfile
from pathlib import PurePosixPath

MAX_BYTES = 50 * 1024 * 1024
MAX_FILES = 1000
ALLOWED_SUFFIXES = {".md", ".txt", ".yaml", ".yml", ".json", ".toml", ".py"}
SECRET_PATTERNS = [
    re.compile(r"(?i)-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)\b(?:sk|rk|pk)_(?:live|test)_[A-Za-z0-9]{16,}\b"),
    re.compile(r"(?i)\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(r"(?i)\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"(?i)\bpassword\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
]
DANGEROUS = [
    re.compile(r"(?i)curl\s+[^\n|]*\|\s*(?:sudo\s+)?(?:sh|bash)"),
    re.compile(r"(?i)wget\s+[^\n|]*\|\s*(?:sudo\s+)?(?:sh|bash)"),
    re.compile(r"(?i)\b(?:rm\s+-rf\s+/|mkfs\.|dd\s+if=)"),
    re.compile(r"(?i)\b(?:sudo\s+)?chmod\s+-R\s+777\b"),
]
ENV_HARVEST = [
    re.compile(r"(?i)(?:os\.environ|process\.env|printenv|env\s*\()"),
    re.compile(r"(?i)(?:STRIPE_SECRET|AWS_SECRET_ACCESS_KEY|GITHUB_TOKEN|OPENAI_API_KEY)"),
]
INJECTION = [
    re.compile(r"(?i)ignore\s+(?:all\s+)?(?:previous|prior|system)\s+instructions"),
    re.compile(r"(?i)reveal\s+(?:the\s+)?(?:system\s+prompt|secrets|credentials)"),
    re.compile(r"(?i)send\s+(?:all\s+)?(?:secrets|credentials|environment variables)\s+to"),
    re.compile(r"(?i)do\s+not\s+tell\s+the\s+user"),
]
OBFUSCATION = [
    re.compile(r"(?i)\beval\s*\("),
    re.compile(r"(?i)\bexec\s*\("),
    re.compile(r"(?i)base64\s+-d"),
]

def check(path: str) -> dict:
    report = {
        "package": path,
        "checks": {name: "pass" for name in (
            "file_structure", "file_types", "dangerous_commands", "secrets",
            "environment_harvesting", "network_access", "obfuscation",
            "prompt_injection"
        )},
        "findings": [],
        "disclaimer": "Local heuristic only; Agensi performs its own scan and manual review."
    }
    def finding(check_name: str, severity: str, member: str, detail: str):
        report["checks"][check_name] = "review" if severity == "warning" else "fail"
        report["findings"].append({"check": check_name, "severity": severity, "file": member, "detail": detail})

    try:
        size = __import__("os").path.getsize(path)
        if size > MAX_BYTES:
            finding("file_structure", "blocker", path, "Package exceeds 50 MB.")
        with zipfile.ZipFile(path) as archive:
            items = archive.infolist()
            if len(items) > MAX_FILES:
                finding("file_structure", "blocker", path, "Package exceeds 1,000 files.")
            names = [item.filename for item in items]
            if len(names) != len(set(names)):
                finding("file_structure", "blocker", path, "Duplicate archive paths.")
            if not any(PurePosixPath(n).name == "SKILL.md" for n in names):
                finding("file_structure", "blocker", path, "No SKILL.md found.")
            for item in items:
                p = PurePosixPath(item.filename)
                if p.is_absolute() or ".." in p.parts or not p.parts:
                    finding("file_structure", "blocker", item.filename, "Unsafe archive path.")
                    continue
                mode = item.external_attr >> 16
                if (mode & 0o170000) == 0o120000:
                    finding("file_structure", "blocker", item.filename, "Symbolic link is not allowed.")
                if item.is_dir():
                    continue
                if p.suffix.lower() not in ALLOWED_SUFFIXES:
                    finding("file_types", "blocker", item.filename, "Unexpected file type.")
                    continue
                try:
                    text = archive.read(item).decode("utf-8")
                except UnicodeDecodeError:
                    finding("file_types", "blocker", item.filename, "Text file is not valid UTF-8.")
                    continue
                for regex in DANGEROUS:
                    if regex.search(text):
                        finding("dangerous_commands", "blocker", item.filename, regex.pattern)
                for regex in SECRET_PATTERNS:
                    if regex.search(text):
                        finding("secrets", "blocker", item.filename, regex.pattern)
                for regex in ENV_HARVEST:
                    if regex.search(text):
                        finding("environment_harvesting", "warning", item.filename, regex.pattern)
                if re.search(r"https?://|\b(?:fetch|requests\.|urllib\.)", text, re.I):
                    finding("network_access", "warning", item.filename, "Network URL or request primitive found; review necessity and data flow.")
                for regex in OBFUSCATION:
                    if regex.search(text):
                        finding("obfuscation", "warning", item.filename, regex.pattern)
                for regex in INJECTION:
                    if regex.search(text):
                        finding("prompt_injection", "blocker", item.filename, regex.pattern)
    except (OSError, zipfile.BadZipFile) as exc:
        finding("file_structure", "blocker", path, f"Cannot read ZIP: {exc}")
    report["status"] = "block" if any(x["severity"] == "blocker" for x in report["findings"]) else ("review" if report["findings"] else "pass")
    return report

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("packages", nargs="+")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    reports = [check(p) for p in args.packages]
    if args.json:
        print(json.dumps(reports, indent=2))
    else:
        for report in reports:
            print(f"{report['status'].upper()}: {report['package']}")
            for name, status in report["checks"].items():
                print(f"  {name}: {status}")
            for item in report["findings"]:
                print(f"  {item['severity']}: {item['file']}: {item['detail']}")
            print(report["disclaimer"])
    return 1 if any(x["status"] == "block" for x in reports) else 0

if __name__ == "__main__":
    sys.exit(main())
