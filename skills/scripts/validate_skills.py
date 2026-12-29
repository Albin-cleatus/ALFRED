#!/usr/bin/env python3
"""Validate ALFRED Skills metadata and source-tree structure."""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "document-intelligence": "alfred-document-intelligence",
    "research-intelligence": "alfred-research-intelligence",
    "code-intelligence": "alfred-code-intelligence",
}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DESCRIPTION_MIN = 40
DESCRIPTION_MAX = 1024
errors: list[str] = []
seen_names: set[str] = set()
FORBIDDEN_SCALAR_STARTS = (124, 62, 38, 42, 33, 123, 125, 91, 93, 44, 39, 34, 37, 64, 96)


def parse_frontmatter(content: str, label: str) -> tuple[str, str] | None:
    """Parse the project's supported, conservative YAML frontmatter subset."""
    match = re.match(r"\A---\r?\n(.*?)(?:\r?\n)---(?:\r?\n|\Z)", content, re.S)
    if not match:
        errors.append(f"{label}: missing or malformed YAML frontmatter")
        return None

    scalar_fields: dict[str, str] = {}
    list_fields: dict[str, list[str]] = {}
    allowed_scalars = {"name", "description", "summary", "version"}
    allowed_lists = {"tags", "keywords", "use_cases"}
    active_list: str | None = None

    for line_number, line in enumerate(match.group(1).splitlines(), start=2):
        if not line.strip():
            continue
        list_item = re.fullmatch(r"  - (\S.*?)", line)
        if list_item and active_list:
            value = list_item.group(1)
            if value != value.strip() or ord(value[0]) in FORBIDDEN_SCALAR_STARTS:
                errors.append(f"{label}:{line_number}: invalid YAML list scalar")
            else:
                list_fields[active_list].append(value)
            continue

        field = re.fullmatch(r"([a-z_]+):[ \t]*(.*)", line)
        if not field:
            errors.append(f"{label}:{line_number}: unsupported or malformed frontmatter field")
            active_list = None
            continue
        key, value = field.groups()
        if key in allowed_lists:
            if key in list_fields or value:
                errors.append(f"{label}:{line_number}: {key} must be a unique YAML block list")
            else:
                list_fields[key] = []
                active_list = key
            continue

        active_list = None
        if key not in allowed_scalars:
            errors.append(f"{label}:{line_number}: unsupported frontmatter field {key}")
            continue
        if key in scalar_fields or not value or value != value.strip() or "\t" in value:
            errors.append(f"{label}:{line_number}: duplicate or invalid frontmatter scalar {key}")
            continue
        if ord(value[0]) in FORBIDDEN_SCALAR_STARTS or value in {"null", "Null", "NULL", "~"}:
            errors.append(f"{label}:{line_number}: {key} must use a plain non-empty YAML scalar")
            continue
        scalar_fields[key] = value

    if not {"name", "description"}.issubset(scalar_fields):
        errors.append(f"{label}: frontmatter must contain name and description")
        return None

    name, description = scalar_fields["name"], scalar_fields["description"]
    if len(name) > 64 or not NAME_RE.fullmatch(name):
        errors.append(f"{label}: name must be a lowercase hyphenated identifier of at most 64 characters")
    if not DESCRIPTION_MIN <= len(description) <= DESCRIPTION_MAX:
        errors.append(f"{label}: description must be between {DESCRIPTION_MIN} and {DESCRIPTION_MAX} characters")
    if "summary" in scalar_fields and not 20 <= len(scalar_fields["summary"]) <= 300:
        errors.append(f"{label}: summary must be between 20 and 300 characters")
    if "version" in scalar_fields and not re.fullmatch(r"\d+\.\d+\.\d+", scalar_fields["version"]):
        errors.append(f"{label}: version must use X.Y.Z format")
    for key, values in list_fields.items():
        if not values:
            errors.append(f"{label}: {key} must contain at least one value")
        if len(values) != len(set(values)):
            errors.append(f"{label}: {key} contains duplicate values")
    return name, description


def inspect_references(skill_dir: Path, label: str) -> None:
    references = skill_dir / "references"
    if not references.exists() and not references.is_symlink():
        return
    if references.is_symlink() or not references.is_dir():
        errors.append(f"{label}: references must be a regular directory")
        return

    for current, dirs, files in os.walk(references, followlinks=False):
        current_path = Path(current)
        for directory in list(dirs):
            candidate = current_path / directory
            if candidate.is_symlink():
                errors.append(f"{label}: symlink directory not permitted: {candidate.relative_to(ROOT)}")
                dirs.remove(directory)
            elif not candidate.is_dir():
                errors.append(f"{label}: invalid reference directory: {candidate.relative_to(ROOT)}")
                dirs.remove(directory)
        for filename in files:
            candidate = current_path / filename
            if candidate.is_symlink():
                errors.append(f"{label}: symlink not permitted: {candidate.relative_to(ROOT)}")
            elif not candidate.is_file():
                errors.append(f"{label}: reference is not a regular file: {candidate.relative_to(ROOT)}")
            elif candidate.suffix.lower() != ".md":
                errors.append(f"{label}: non-Markdown reference: {candidate.relative_to(ROOT)}")


for folder, expected_name in EXPECTED.items():
    skill_dir = ROOT / folder
    path = skill_dir / "SKILL.md"
    if skill_dir.is_symlink() or path.is_symlink() or not path.is_file():
        errors.append(f"Missing or unsafe skill file: {folder}/SKILL.md")
        continue
    try:
        content = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError) as error:
        errors.append(f"{folder}: SKILL.md cannot be read as UTF-8: {error}")
        continue

    parsed = parse_frontmatter(content, f"{folder}/SKILL.md")
    if parsed:
        name, _description = parsed
        if name != expected_name:
            errors.append(f"{folder}: expected name {expected_name}")
        if name in seen_names:
            errors.append(f"{folder}: duplicate skill name {name}")
        seen_names.add(name)

    if len(content) < 1500:
        errors.append(f"{folder}: skill instructions appear incomplete")
    for required in ("## Workflow", "## Safety and trust", "## Failure handling", "## Output contract"):
        if required not in content:
            errors.append(f"{folder}: missing required section {required}")
    inspect_references(skill_dir, folder)

if errors:
    print("\n".join("ERROR: " + error for error in errors))
    sys.exit(1)

print(f"ALFRED Skills metadata and source structure checks passed for {len(seen_names)} unique skills.")
