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
    path = PurePosixPath(name)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        return False
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ._-")
    return all(
        part and not part.startswith("-") and all(char in allowed for char in part)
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
    if not references.exists():
        return
    if references.is_symlink() or not references.is_dir():
        raise SystemExit(f"Invalid references directory: {references}")
    for source in sorted(references.rglob("*")):
        if source.is_symlink():
            raise SystemExit(f"Symlink not permitted: {source}")
        if source.is_dir():
            continue
        if source.suffix.lower() != ".md":
            raise SystemExit(f"Only Markdown references may be packaged: {source}")
        relative = source.relative_to(skill_dir).as_posix()
        arcname = relative if base == "." else f"{base}/{relative}"
        add_text(archive, arcname, source)


def validate_skill_text(text: str, member: str) -> str:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise SystemExit(f"Missing or malformed YAML frontmatter: {member}")
    metadata = match.group(1)
    name = re.search(r"^name:\s*([a-z0-9-]+)\s*$", metadata, re.M)
    description = re.search(r"^description:\s*(.+)$", metadata, re.M)
    if not name or not description or len(description.group(1).strip()) < 40:
        raise SystemExit(f"Skill name or description is invalid: {member}")
    return name.group(1)


def verify_package(path: Path, expected_skills: int) -> None:
    if path.stat().st_size > MAX_BYTES:
        raise SystemExit(f"Package exceeds Agensi 50 MB limit: {path.name}")
    with zipfile.ZipFile(path) as archive:
        infos = archive.infolist()
        names = [item.filename for item in infos]
        if len(infos) > MAX_FILES:
            raise SystemExit(f"Package exceeds Agensi 1,000-file limit: {path.name}")
        if len(names) != len(set(names)):
            raise SystemExit(f"Duplicate ZIP members: {path.name}")

        skill_members = [name for name in names if PurePosixPath(name).name == "SKILL.md"]
        if len(skill_members) != expected_skills:
            raise SystemExit(f"Unexpected SKILL.md count in {path.name}")

        skill_names: list[str] = []
        for item in infos:
            if not safe_member(item.filename):
                raise SystemExit(f"Unsafe ZIP member {item.filename!r}")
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


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("core_included") is not False:
        raise SystemExit("Refusing to package: core_included must be false")
    if not COPYRIGHT.is_file():
        raise SystemExit("Missing creator ownership notice")

    packages = manifest.get("packages", [])
    if not packages or len(packages) > 50:
        raise SystemExit("Manifest must contain 1 to 50 skills")
    release = manifest["release"]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+-rc\.[0-9]+", release):
        raise SystemExit("Release must use the explicit X.Y.Z-rc.N candidate format")

    DIST.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []
    skill_sources: list[tuple[str, Path]] = []
    package_ids: set[str] = set()

    for item in packages:
        package_id = item["id"]
        if package_id in package_ids or not re.fullmatch(r"[a-z0-9-]+", package_id):
            raise SystemExit(f"Invalid or duplicate package id: {package_id}")
        package_ids.add(package_id)

        skill_path = (ROOT / item["path"]).resolve()
        if not skill_path.is_file() or ROOT.resolve() not in skill_path.parents:
            raise SystemExit(f"Invalid or missing skill path: {item['path']}")
        if skill_path.is_symlink():
            raise SystemExit(f"Symlink skill source not permitted: {skill_path}")
        skill_text = skill_path.read_text(encoding="utf-8")
        validate_skill_text(skill_text, str(skill_path))
        output = DIST / f"{package_id}-{release}.zip"

        with zipfile.ZipFile(output, "w") as archive:
            add_bytes(archive, "SKILL.md", skill_text.encode("utf-8"))
            add_bytes(archive, "README.md", README.encode("utf-8"))
            add_bytes(
                archive,
                "COPYRIGHT-NOTICE.md",
                COPYRIGHT.read_text(encoding="utf-8").encode("utf-8"),
            )
            add_references(archive, ".", skill_path.parent)

        verify_package(output, 1)
        outputs.append(output)
        skill_sources.append((f"{package_id.removeprefix('alfred-')}/SKILL.md", skill_path))

    pack_id = manifest.get("pack_id", "alfred-intelligence-skills")
    if not re.fullmatch(r"[a-z0-9-]+", pack_id):
        raise SystemExit(f"Invalid pack id: {pack_id}")
    pack = DIST / f"{pack_id}-{release}.zip"

    with zipfile.ZipFile(pack, "w") as archive:
        add_bytes(archive, "README.md", README.encode("utf-8"))
        add_bytes(
            archive,
            "COPYRIGHT-NOTICE.md",
            COPYRIGHT.read_text(encoding="utf-8").encode("utf-8"),
        )
        for arcname, source in skill_sources:
            add_text(archive, arcname, source)
            add_references(archive, arcname.split("/")[0], source.parent)

    verify_package(pack, len(skill_sources))
    outputs.append(pack)

    sums = DIST / "SHA256SUMS.txt"
    sums.write_text(
        "".join(f"{sha256(path)}  {path.name}\n" for path in outputs),
        encoding="utf-8",
    )
    print(f"Built {len(outputs) - 1} standalone release-candidate packages and one combined pack.")
    for path in outputs:
        print(f"{path.name}  {path.stat().st_size} bytes  sha256={sha256(path)}")
    print("Release candidate only. Agensi official scan and manual review remain external gates.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
