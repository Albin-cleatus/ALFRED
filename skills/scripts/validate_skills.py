#!/usr/bin/env python3
"""Validate ALFRED Skills frontmatter, identity and required structure."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "document-intelligence": "alfred-document-intelligence",
    "research-intelligence": "alfred-research-intelligence",
    "code-intelligence": "alfred-code-intelligence",
}
errors: list[str] = []
seen_names: set[str] = set()

for folder, expected_name in EXPECTED.items():
    path = ROOT / folder / "SKILL.md"
    if path.is_symlink() or not path.is_file():
        errors.append(f"Missing or unsafe skill file: {folder}/SKILL.md")
        continue
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{folder}: SKILL.md is not valid UTF-8")
        continue

    match = re.match(r"^---\n(.*?)\n---\n", content, re.S)
    if not match:
        errors.append(f"{folder}: missing or malformed YAML front matter")
        continue

    metadata = match.group(1)
    name = re.search(r"^name:\s*([a-z0-9-]+)\s*$", metadata, re.M)
    description = re.search(r"^description:\s*(.+)$", metadata, re.M)
    if not name or name.group(1) != expected_name:
        errors.append(f"{folder}: expected name {expected_name}")
    elif name.group(1) in seen_names:
        errors.append(f"{folder}: duplicate skill name {name.group(1)}")
    else:
        seen_names.add(name.group(1))

    if not description:
        errors.append(f"{folder}: description is missing or not a single-line scalar")
    elif not 40 <= len(description.group(1).strip()) <= 1024:
        errors.append(f"{folder}: description must be between 40 and 1,024 characters")

    if len(content) < 1500:
        errors.append(f"{folder}: skill instructions appear incomplete")

    required_any = [
        ("workflow", ("## Workflow", "## Operating procedure")),
        ("safety", ("## Safety and trust", "## Safety and privacy")),
        ("failure handling", ("## Failure handling", "## Failure rules")),
    ]
    for label, alternatives in required_any:
        if not any(section in content for section in alternatives):
            errors.append(f"{folder}: missing {label} section")

    references = path.parent / "references"
    if references.exists():
        if references.is_symlink() or not references.is_dir():
            errors.append(f"{folder}: references must be a regular directory")
        else:
            for reference in references.rglob("*"):
                if reference.is_symlink():
                    errors.append(f"{folder}: symlink not permitted: {reference.relative_to(ROOT)}")
                elif reference.is_file() and reference.suffix.lower() != ".md":
                    errors.append(f"{folder}: non-Markdown reference: {reference.relative_to(ROOT)}")

if errors:
    print("\n".join("ERROR: " + error for error in errors))
    sys.exit(1)

print(f"ALFRED Skills metadata and structure checks passed for {len(seen_names)} unique skills.")
