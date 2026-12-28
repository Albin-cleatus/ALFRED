#!/usr/bin/env python3
"""Build Agensi-compatible ALFRED Skills preview ZIPs and checksums."""
from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
DIST = REPO / "dist" / "skills"
MANIFEST = ROOT / "package-manifest.json"
COPYRIGHT = ROOT / "COMMERCIAL-LICENCE.md"
README = """# ALFRED Intelligence Skills

This ZIP contains portable SKILL.md instructions. Each skill is independently
named and described in its YAML frontmatter. Use with an agent host that
supports the SKILL.md format.

The skills do not include ALFRED Core, a model, a hosted service, credentials,
private runtime assets or bundled third-party dependencies.

See COPYRIGHT-NOTICE.md for creator attribution and the relationship with
Agensi's platform terms. Host tools, permissions and model capabilities vary.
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
    allowed = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ._-')
    return all(part and not part.startswith('-') and all(char in allowed for char in part) for part in path.parts)

def add_text(archive: zipfile.ZipFile, arcname: str, source: Path) -> None:
    if not safe_member(arcname):
        raise SystemExit(f"Unsafe package path: {arcname}")
    archive.write(source, arcname)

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
def verify_package(path: Path, expected_skills: int) -> None:
    if path.stat().st_size > 50 * 1024 * 1024:
        raise SystemExit(f"Package exceeds Agensi 50 MB limit: {path.name}")
    with zipfile.ZipFile(path) as archive:
        infos = archive.infolist()
        names = [item.filename for item in infos]
        if len(infos) > 1000:
            raise SystemExit(f"Package exceeds Agensi 1,000-file limit: {path.name}")
        if len(names) != len(set(names)):
            raise SystemExit(f"Duplicate ZIP members: {path.name}")
        if sum(name.endswith("SKILL.md") for name in names) != expected_skills:
            raise SystemExit(f"Unexpected SKILL.md count in {path.name}")
        for item in infos:
            if not safe_member(item.filename):
                raise SystemExit(f"Unsafe ZIP member {item.filename!r}")
            mode = item.external_attr >> 16
            if (mode & 0o170000) == 0o120000:
                raise SystemExit(f"Symlink not permitted: {item.filename}")
            if not item.is_dir() and not item.filename.endswith(".md"):
                raise SystemExit(f"Non-text payload not permitted: {item.filename}")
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
    DIST.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []
    skill_sources: list[tuple[str, Path]] = []

    for item in packages:
        skill_path = (ROOT / item["path"]).resolve()
        if not skill_path.is_file() or ROOT.resolve() not in skill_path.parents:
            raise SystemExit(f"Invalid or missing skill path: {item['path']}")
        text = skill_path.read_text(encoding="utf-8")
        if not text.startswith("---\n") or "\nname:" not in text or "\ndescription:" not in text:
            raise SystemExit(f"Missing required SKILL.md frontmatter: {skill_path}")
        package_id = item["id"]
        output = DIST / f"{package_id}-{release}-preview.zip"
        with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            archive.writestr("SKILL.md", text)
            archive.writestr("README.md", README)
            archive.writestr("COPYRIGHT-NOTICE.md", COPYRIGHT.read_text(encoding="utf-8"))
            add_references(archive, ".", skill_path.parent)
        verify_package(output, 1)
        outputs.append(output)
        skill_sources.append((f"{item['id']}/SKILL.md", skill_path))

    pack_id = manifest.get("pack_id", "alfred-intelligence-skills")
    pack = DIST / f"{pack_id}-{release}-preview.zip"
    with zipfile.ZipFile(pack, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        archive.writestr("README.md", README)
        archive.writestr("COPYRIGHT-NOTICE.md", COPYRIGHT.read_text(encoding="utf-8"))
        for arcname, source in skill_sources:
            add_text(archive, arcname, source)
            add_references(archive, arcname.split("/")[0], source.parent)
    verify_package(pack, len(skill_sources))
    outputs.append(pack)

    sums = DIST / "SHA256SUMS.txt"
    sums.write_text("".join(f"{sha256(path)}  {path.name}\n" for path in outputs), encoding="utf-8")
    print(f"Built {len(outputs) - 1} standalone previews and one Agensi skill-pack preview.")
    for path in outputs:
        print(f"{path.name}  {path.stat().st_size} bytes  sha256={sha256(path)}")
    print("Preview packages only. Official Agensi scan and manual review are still required.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
