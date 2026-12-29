#!/usr/bin/env python3
"""Build deterministic ALFRED Skills release-candidate ZIPs and checksums."""
from __future__ import annotations

import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
DIST = REPO / "dist" / "skills"
MANIFEST = ROOT / "package-manifest.json"
COPYRIGHT = ROOT / "COMMERCIAL-LICENCE.md"
MAX_BYTES = 50 * 1024 * 1024
MAX_UNCOMPRESSED_BYTES = 100 * 1024 * 1024
MAX_FILES = 1000
ZIP_TIME = (1980, 1, 1, 0, 0, 0)

README = """# ALFRED Intelligence Skills

This release-candidate ZIP contains portable SKILL.md instructions. Each skill
is independently named and described in its YAML frontmatter. Use with an
agent host that supports the SKILL.md format.

The package does not include ALFRED Core, an AI model, a hosted service,
credentials, private runtime assets or bundled third-party dependencies.

This is a release candidate, not an Agensi-approved listing or a claim of
universal host compatibility. The marketplace's official security scan and
manual review remain separate requirements.

See COPYRIGHT-NOTICE.md for creator attribution and distribution context.
Host tools, permissions and model capabilities vary.
"""


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_member(name: str) -> bool:
    if not isinstance(name, str) or not name or "\\" in name or "\x00" in name:
        return False
    path = PurePosixPath(name)
    if path.is_absolute() or ".." in path.parts or not path.parts or path.as_posix() != name:
        return False
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ._-")
    return all(
        part and part not in {".", ".."} and not part.startswith("-")
        and all(char in allowed for char in part)
        for part in path.parts
    )


def add_bytes(archive: zipfile.ZipFile, arcname: str, data: bytes) -> None:
    if not safe_member(arcname):
        raise SystemExit(f"Unsafe package path: {arcname}")
    info = zipfile.ZipInfo(arcname, date_time=ZIP_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o100644 << 16
    info.create_system = 3
    archive.writestr(info, data)


def add_text(archive: zipfile.ZipFile, arcname: str, source: Path) -> None:
    if source.is_symlink() or not source.is_file():
        raise SystemExit(f"Only regular files may be packaged: {source}")
    add_bytes(archive, arcname, source.read_bytes())


def add_references(archive: zipfile.ZipFile, base: str, skill_dir: Path) -> None:
    references = skill_dir / "references"
    if not references.exists() and not references.is_symlink():
        return
    if references.is_symlink() or not references.is_dir():
        raise SystemExit(f"Invalid references directory: {references}")
    for source in sorted(references.rglob("*")):
        if source.is_symlink():
            raise SystemExit(f"Symlink not permitted: {source}")
        if source.is_dir():
            continue
        if not source.is_file() or source.suffix.lower() != ".md":
            raise SystemExit(f"Only regular Markdown references may be packaged: {source}")
        relative = source.relative_to(skill_dir).as_posix()
        arcname = relative if base == "." else f"{base}/{relative}"
        add_text(archive, arcname, source)


def validate_skill_text(text: str, member: str) -> str:
    match = re.match(r"\\A---\\r?\\n(.*?)(?:\\r?\\n)---(?:\\r?\\n|\\Z)", text, re.S)
    if not match:
        raise SystemExit(f"Missing or malformed YAML frontmatter: {member}")
    scalars: dict[str, str] = {}
    lists: dict[str, list[str]] = {}
    scalar_keys = {"name", "description", "summary", "version"}
    list_keys = {"tags", "keywords", "use_cases"}
    active_list: str | None = None
    for line in match.group(1).splitlines():
        item = re.fullmatch(r"  - ([^\\s].*?)", line)
        if item and active_list:
            value = item.group(1)
            if value != value.strip() or value[0] in "|>&*!{}[],'\\"%@`":
                raise SystemExit(f"Invalid YAML list scalar in {member}")
            lists[active_list].append(value)
            continue
        field = re.fullmatch(r"([a-z_]+):(?:[ \\t]*(.*))?", line)
        if not field:
            raise SystemExit(f"Malformed YAML frontmatter in {member}: {line!r}")
        key, value = field.groups()
        if key in list_keys:
            if key in lists or value not in (None, ""):
                raise SystemExit(f"Invalid or duplicate list field {key} in {member}")
            lists[key] = []
            active_list = key
            continue
        active_list = None
        if key not in scalar_keys or key in scalars or not value or value != value.strip() or "\\t" in value:
            raise SystemExit(f"Unknown, duplicate or invalid frontmatter field {key} in {member}")
        if value[0] in "|>&*!{}[],'\\"%@`" or value in {"null", "Null", "NULL", "~"}:
            raise SystemExit(f"Invalid plain YAML scalar {key} in {member}")
        scalars[key] = value
    if not {"name", "description"}.issubset(scalars):
        raise SystemExit(f"Frontmatter must contain name and description: {member}")
    name, description = scalars["name"], scalars["description"]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        raise SystemExit(f"Invalid skill name in {member}")
    if not 40 <= len(description) <= 1024:
        raise SystemExit(f"Invalid skill description length in {member}")
    if "summary" in scalars and not 20 <= len(scalars["summary"]) <= 300:
        raise SystemExit(f"Invalid summary length in {member}")
    if "version" in scalars and not re.fullmatch(r"\\d+\\.\\d+\\.\\d+", scalars["version"]):
        raise SystemExit(f"Invalid version in {member}; expected X.Y.Z")
    for key, values in lists.items():
        if not values or len(values) != len(set(values)):
            raise SystemExit(f"Empty or duplicate values in {key} for {member}")
    if not text[match.end():].strip():
        raise SystemExit(f"Skill instructions are empty: {member}")
    return name


def verify_package(path: Path, expected_skills: int, require_root_skill: bool = False) -> None:
    if path.stat().st_size > MAX_BYTES:
        raise SystemExit(f"Package exceeds Agensi 50 MB limit: {path.name}")
    try:
        with zipfile.ZipFile(path) as archive:
            infos = archive.infolist()
            names = [item.filename for item in infos]
            if len(infos) > MAX_FILES:
                raise SystemExit(f"Package exceeds Agensi 1,000-file limit: {path.name}")
            if len(names) != len(set(names)):
                raise SystemExit(f"Duplicate ZIP members: {path.name}")
            if require_root_skill and "SKILL.md" not in names:
                raise SystemExit(f"Standalone package must contain root-level SKILL.md: {path.name}")

            skill_members = [name for name in names if PurePosixPath(name).name == "SKILL.md"]
            if len(skill_members) != expected_skills:
                raise SystemExit(f"Unexpected SKILL.md count in {path.name}")
            if require_root_skill and skill_members != ["SKILL.md"]:
                raise SystemExit(f"Standalone package must have exactly one root SKILL.md: {path.name}")

            total_uncompressed = sum(item.file_size for item in infos)
            if total_uncompressed > MAX_UNCOMPRESSED_BYTES:
                raise SystemExit(f"Package expands beyond the 100 MB safety limit: {path.name}")

            skill_names: list[str] = []
            for item in infos:
                if not safe_member(item.filename.rstrip("/")):
                    raise SystemExit(f"Unsafe ZIP member {item.filename!r}")
                if item.flag_bits & 0x1:
                    raise SystemExit(f"Encrypted ZIP members are not permitted: {item.filename}")
                mode = item.external_attr >> 16
                if mode & 0o170000 == 0o120000:
                    raise SystemExit(f"Symlink not permitted: {item.filename}")
                if item.is_dir():
                    continue
                if not item.filename.lower().endswith(".md"):
                    raise SystemExit(f"Non-Markdown payload not permitted: {item.filename}")
                try:
                    text = archive.read(item).decode("utf-8")
                except UnicodeDecodeError as error:
                    raise SystemExit(f"Invalid UTF-8 in {item.filename}: {error}") from error
                if PurePosixPath(item.filename).name == "SKILL.md":
                    skill_names.append(validate_skill_text(text, item.filename))
            if len(skill_names) != len(set(skill_names)):
                raise SystemExit(f"Duplicate skill names in {path.name}")
            bad = archive.testzip()
            if bad:
                raise SystemExit(f"Corrupt ZIP member {bad}: {path.name}")
    except (zipfile.BadZipFile, OSError, EOFError, RuntimeError) as error:
        raise SystemExit(f"Cannot safely inspect package {path.name}: {error}") from error


def safe_source_path(relative: str) -> Path:
    if not isinstance(relative, str) or not relative or "\\" in relative:
        raise SystemExit(f"Invalid manifest source path: {relative!r}")
    rel = PurePosixPath(relative)
    if rel.is_absolute() or ".." in rel.parts or rel.as_posix() != relative:
        raise SystemExit(f"Unsafe manifest source path: {relative!r}")
    candidate = ROOT.joinpath(*rel.parts)
    current = ROOT
    for part in rel.parts:
        current = current / part
        if current.is_symlink():
            raise SystemExit(f"Symlink source path not permitted: {relative}")
    resolved = candidate.resolve()
    if ROOT.resolve() not in resolved.parents or not resolved.is_file():
        raise SystemExit(f"Invalid or missing skill source: {relative}")
    return resolved


def main() -> int:
    if MANIFEST.is_symlink() or COPYRIGHT.is_symlink():
        raise SystemExit("Manifest and ownership notice must not be symlinks")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("core_included") is not False:
        raise SystemExit("Refusing to package: core_included must be false")
    if not COPYRIGHT.is_file():
        raise SystemExit("Missing creator ownership notice")

    packages = manifest.get("packages", [])
    if not packages or len(packages) > 50:
        raise SystemExit("Manifest must contain 1 to 50 skills")
    release = manifest.get("release", "")
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+-rc\.[0-9]+", release):
        raise SystemExit("Release must use the explicit X.Y.Z-rc.N candidate format")

    DIST.mkdir(parents=True, exist_ok=True)
    # Remove only generated ZIPs and the generated checksum file to prevent stale
    # packages from an earlier release being uploaded with the current artifact.
    for old_package in DIST.glob("*.zip"):
        old_package.unlink()
    sums = DIST / "SHA256SUMS.txt"
    if sums.exists():
        sums.unlink()

    outputs: list[Path] = []
    skill_sources: list[tuple[str, Path]] = []
    package_ids: set[str] = set()
    source_paths: set[Path] = set()

    for item in packages:
        if not isinstance(item, dict):
            raise SystemExit("Each manifest package must be an object")
        package_id = item.get("id", "")
        if not re.fullmatch(r"[a-z0-9-]+", package_id) or package_id in package_ids:
            raise SystemExit(f"Invalid or duplicate package id: {package_id}")
        package_ids.add(package_id)

        skill_path = safe_source_path(item.get("path", ""))
        if skill_path in source_paths or skill_path.name != "SKILL.md":
            raise SystemExit(f"Duplicate or non-SKILL.md source path: {item.get('path')}")
        source_paths.add(skill_path)
        skill_text = skill_path.read_text(encoding="utf-8")
        validate_skill_text(skill_text, str(skill_path))
        output = DIST / f"{package_id}-{release}.zip"

        with zipfile.ZipFile(output, "w") as archive:
            add_bytes(archive, "SKILL.md", skill_text.encode("utf-8"))
            add_bytes(archive, "README.md", README.encode("utf-8"))
            add_bytes(archive, "COPYRIGHT-NOTICE.md", COPYRIGHT.read_text(encoding="utf-8").encode("utf-8"))
            add_references(archive, ".", skill_path.parent)

        verify_package(output, 1, require_root_skill=True)
        outputs.append(output)
        skill_sources.append((f"{package_id.removeprefix('alfred-')}/SKILL.md", skill_path))

    pack_id = manifest.get("pack_id", "alfred-intelligence-skills")
    if not re.fullmatch(r"[a-z0-9-]+", pack_id):
        raise SystemExit(f"Invalid pack id: {pack_id}")
    pack = DIST / f"{pack_id}-{release}.zip"

    with zipfile.ZipFile(pack, "w") as archive:
        add_bytes(archive, "README.md", README.encode("utf-8"))
        add_bytes(archive, "COPYRIGHT-NOTICE.md", COPYRIGHT.read_text(encoding="utf-8").encode("utf-8"))
        for arcname, source in skill_sources:
            add_text(archive, arcname, source)
            add_references(archive, arcname.split("/")[0], source.parent)

    verify_package(pack, len(skill_sources), require_root_skill=False)
    outputs.append(pack)

    sums.write_text("".join(f"{sha256(path)}  {path.name}\n" for path in outputs), encoding="utf-8")
    print(f"Built {len(outputs) - 1} standalone release-candidate packages and one combined pack.")
    for path in outputs:
        print(f"{path.name}  {path.stat().st_size} bytes  sha256={sha256(path)}")
    print("Release candidate only. Agensi official scan and manual review remain external gates.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
