#!/usr/bin/env python3
"""Build reproducible ALFRED Skills development-preview ZIP packages."""
from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
DIST = REPO / "dist" / "skills"
MANIFEST = ROOT / "package-manifest.json"
COMMON = [
    ROOT / "SECURITY.md",
]
README_TEXT = """# ALFRED Skills development preview

This archive contains one standalone ALFRED skill instruction set.

Status: development preview 0.1.0. Not approved for resale or public distribution.
ALFRED Core is not included.

Extract this archive and provide the SKILL.md file to a compatible agent host
that supports portable skill instructions. Host-specific installation steps,
tool availability and permissions remain the responsibility of the operator.

See LICENSE-STATUS.txt before use. This preview does not grant commercial
redistribution rights or replace marketplace terms.
"""

LICENCE_STATUS = """ALFRED Skills 0.1.0 development preview

This package is supplied for owner-controlled evaluation and testing only.
The proposed commercial licence remains a draft and has not been approved.
No right to resell, redistribute, sublicense or publicly publish this package
is granted by this development preview.

ALFRED Core, its source code, runtime, configuration, credentials and model
assets are excluded.

Do not upload this preview to a marketplace or offer it for sale.
"""

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("core_included") is not False:
        raise SystemExit("Refusing to package: core_included must be false")
    release = manifest["release"]
    DIST.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []

    for item in manifest["packages"]:
        skill_path = (ROOT / item["path"]).resolve()
        if not skill_path.is_file() or ROOT.resolve() not in skill_path.parents:
            raise SystemExit(f"Invalid or missing skill path: {item['path']}")
        skill_text = skill_path.read_text(encoding="utf-8")
        if not skill_text.startswith("---\n"):
            raise SystemExit(f"Missing skill front matter: {skill_path}")
        package_id = item["id"]
        output = DIST / f"{package_id}-{release}-preview.zip"
        with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            archive.writestr("SKILL.md", skill_text)
            archive.writestr("README.md", README_TEXT)
            archive.writestr("LICENSE-STATUS.txt", LICENCE_STATUS)
            for common in COMMON:
                if common.is_file():
                    archive.write(common, f"references/{common.name}")
        with zipfile.ZipFile(output) as archive:
            names = archive.namelist()
            if names.count("SKILL.md") != 1 or "LICENSE-STATUS.txt" not in names:
                raise SystemExit(f"Package integrity check failed: {output.name}")
            if any(name.startswith(("/", "../")) or "/../" in name for name in names):
                raise SystemExit(f"Unsafe archive path in {output.name}")
        outputs.append(output)

    sums = DIST / "SHA256SUMS.txt"
    sums.write_text("".join(f"{sha256(path)}  {path.name}\n" for path in outputs), encoding="utf-8")
    print(f"Built {len(outputs)} development-preview packages in {DIST}")
    for path in outputs:
        print(f"{path.name}  {path.stat().st_size} bytes  sha256={sha256(path)}")
    print(f"Checksum file: {sums.name}")
    print("These are evaluation artefacts, not approved commercial releases.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
