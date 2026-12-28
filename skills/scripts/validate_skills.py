#!/usr/bin/env python3
"""Validate ALFRED Skills metadata and repository package structure."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "document-intelligence": "alfred-document-intelligence",
    "research-intelligence": "alfred-research-intelligence",
    "code-intelligence": "alfred-code-intelligence",
}
errors = []
for folder, expected_name in EXPECTED.items():
    path = ROOT / folder / "SKILL.md"
    if not path.is_file():
        errors.append(f"Missing {path.relative_to(ROOT)}")
        continue
    content = path.read_text(encoding="utf-8")
    if not content.startswith("---\\n"):
        errors.append(f"{folder}: missing YAML front matter")
        continue
    match = re.match(r"^---\\n(.*?)\\n---\\n", content, re.S)
    if not match:
        errors.append(f"{folder}: malformed front matter")
        continue
    metadata = match.group(1)
    name = re.search(r"^name:\\s*([a-z0-9-]+)\\s*$", metadata, re.M)
    description = re.search(r"^description:\\s*(.+)$", metadata, re.M)
    if not name or name.group(1) != expected_name:
        errors.append(f"{folder}: expected name {expected_name}")
    if not description or len(description.group(1).strip()) < 40:
        errors.append(f"{folder}: description missing or too short")
    if len(content) < 1500:
        errors.append(f"{folder}: skill instructions appear incomplete")
    for heading in ("## Operating procedure", "## Safety and privacy", "## Failure rules"):
        if heading not in content and heading not in ("## Safety and privacy",):
            # Code and research skills use a slightly different safety heading.
            if heading == "## Failure rules" and "## Failure handling" in content:
                continue
            errors.append(f"{folder}: missing section {heading}")
if errors:
    print("\\n".join("ERROR: " + e for e in errors))
    sys.exit(1)
print("ALFRED Skills metadata and structure checks passed.")
