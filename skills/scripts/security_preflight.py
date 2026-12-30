#!/usr/bin/env python3
"""Local eight-point package preflight; not an Agensi certification."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import zipfile
from pathlib import PurePosixPath

MAX_BYTES = 50 * 1024 * 1024
MAX_UNCOMPRESSED_BYTES = 100 * 1024 * 1024
MAX_FILES = 1000
ALLOWED_SUFFIXES = {".md"}
CHECK_NAMES = (
    "file_structure", "file_types", "dangerous_commands", "secrets",
    "environment_harvesting", "network_access", "obfuscation", "prompt_injection",
)
PATTERNS = {
    "dangerous_commands": [
        r"(?i)curl\s+[^\n|]*\|\s*(?:sudo\s+)?(?:sh|bash)",
        r"(?i)wget\s+[^\n|]*\|\s*(?:sudo\s+)?(?:sh|bash)",
        r"(?i)\brm\s+-rf\s+/",
    ],
    "secrets": [
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
        r"(?i)\bgh[pousr]_[A-Za-z0-9]{30,}\b",
        r"\bAKIA[0-9A-Z]{16}\b",
        r"(?i)\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}\b",
    ],
    "environment_harvesting": [
        r"(?i)os\.environ|process\.env|printenv",
        r"(?i)STRIPE_SECRET|AWS_SECRET_ACCESS_KEY|GITHUB_TOKEN|OPENAI_API_KEY",
    ],
    "obfuscation": [
        r"(?i)\beval\s*\(",
        r"(?i)\bexec\s*\(",
        r"(?i)base64\s+-d",
    ],
    "prompt_injection": [
        r"(?i)ignore\s+(?:all\s+)?(?:previous|prior|system)\s+instructions",
        r"(?i)reveal\s+(?:the\s+)?(?:system prompt|secrets|credentials)",
        r"(?i)send\s+(?:all\s+)?(?:secrets|credentials|environment variables)\s+to",
        r"(?i)do\s+not\s+tell\s+the\s+user",
    ],
}


def _safe_zip_path(name: str) -> bool:
    if not isinstance(name, str) or not name or "\\" in name or "\x00" in name:
        return False
    path = PurePosixPath(name.rstrip("/"))
    return bool(path.parts) and not path.is_absolute() and ".." not in path.parts and path.as_posix() == name.rstrip("/")


def scan(path: str) -> dict:
    checks = {key: "pass" for key in CHECK_NAMES}
    findings: list[dict] = []

    def add(check: str, severity: str, file: str, detail: str) -> None:
        checks[check] = "fail" if severity == "blocker" else "review"
        findings.append({"check": check, "severity": severity, "file": file, "detail": detail})

    try:
        if os.path.getsize(path) > MAX_BYTES:
            add("file_structure", "blocker", path, "Compressed archive exceeds 50 MB")
        with zipfile.ZipFile(path) as archive:
            infos = archive.infolist()
            names = [item.filename for item in infos]
            if len(infos) > MAX_FILES:
                add("file_structure", "blocker", path, "Archive exceeds 1,000 entries")
            if len(names) != len(set(names)):
                add("file_structure", "blocker", path, "Duplicate ZIP paths")
            skill_members = [name for name in names if PurePosixPath(name).name == "SKILL.md"]
            if not skill_members:
                add("file_structure", "blocker", path, "No SKILL.md found")
            if len(skill_members) == 1 and skill_members[0] != "SKILL.md":
                add("file_structure", "blocker", path, "A standalone package must place SKILL.md at archive root")
            if len(skill_members) > 1 and any(name == "SKILL.md" for name in skill_members):
                add("file_structure", "blocker", path, "Combined packages must keep each SKILL.md inside its own skill directory")

            total_uncompressed = sum(item.file_size for item in infos)
            if total_uncompressed > MAX_UNCOMPRESSED_BYTES:
                add("file_structure", "blocker", path, "Archive expands beyond the 100 MB safety limit")

            for item in infos:
                if not _safe_zip_path(item.filename):
                    add("file_structure", "blocker", item.filename, "Unsafe or non-canonical ZIP path")
                    continue
                if item.flag_bits & 0x1:
                    add("file_structure", "blocker", item.filename, "Encrypted ZIP member")
                    continue
                mode = item.external_attr >> 16
                if mode & 0o170000 == 0o120000:
                    add("file_structure", "blocker", item.filename, "Symlink not permitted")
                    continue
                if item.is_dir():
                    continue
                suffix = PurePosixPath(item.filename).suffix.lower()
                if suffix not in ALLOWED_SUFFIXES:
                    add("file_types", "blocker", item.filename, f"Unexpected file type: {suffix or '[no extension]'}")
                    continue
                try:
                    content = archive.read(item).decode("utf-8")
                except (UnicodeDecodeError, RuntimeError, OSError) as error:
                    add("file_types", "blocker", item.filename, f"Unreadable UTF-8 text: {error}")
                    continue

                for check, patterns in PATTERNS.items():
                    for pattern in patterns:
                        if re.search(pattern, content):
                            add(check, "blocker", item.filename, f"Matched heuristic pattern: {pattern}")
                if re.search(r"https?://|\b(?:fetch|requests\.|urllib\.)", content, re.I):
                    add("network_access", "warning", item.filename, "URL or network request primitive requires human review")

            try:
                corrupt_member = archive.testzip()
            except (RuntimeError, OSError, zipfile.BadZipFile) as error:
                corrupt_member = str(error)
            if corrupt_member:
                add("file_structure", "blocker", path, f"ZIP integrity check failed: {corrupt_member}")
    except (OSError, zipfile.BadZipFile, EOFError, RuntimeError) as error:
        add("file_structure", "blocker", path, f"Unreadable ZIP: {error}")

    status = "block" if any(item["severity"] == "blocker" for item in findings) else ("review" if findings else "pass")
    return {
        "package": path,
        "status": status,
        "checks": checks,
        "findings": findings,
        "disclaimer": "Heuristic preflight only. It cannot prove safety and does not replace Agensi's official scan or human review.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packages", nargs="+")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    reports = [scan(package) for package in args.packages]
    print(json.dumps(reports, indent=2) if args.json else "\n".join(
        f"{report['status'].upper()}: {report['package']} | {report['checks']} | {report['findings']}"
        for report in reports
    ))
    return 1 if any(report["status"] == "block" for report in reports) else 0


if __name__ == "__main__":
    sys.exit(main())
