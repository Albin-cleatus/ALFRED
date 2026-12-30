"""Regression tests for ALFRED Skills package construction and verification."""
import hashlib
import importlib.util
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_packages.py"
SPEC = importlib.util.spec_from_file_location("alfred_build_packages", SCRIPT)
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


def write_skill(path: Path, name="test-skill", description="A sufficiently descriptive test skill for package validation."):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\nname: {name}\ndescription: {description}\n---\n# Test skill\nInstructions.", encoding="utf-8")


class PackageBuilderTests(unittest.TestCase):
    def test_safe_member_accepts_normal_skill_path(self):
        self.assertTrue(builder.safe_member("document-intelligence/SKILL.md"))

    def test_safe_member_rejects_traversal_and_noncanonical_paths(self):
        for path in ("../secret.txt", "a/../../secret.txt", "a//b.md", "a/./b.md", "/absolute.md", "bad\\name.md", "bad\x00name.md"):
            with self.subTest(path=path):
                self.assertFalse(builder.safe_member(path))

    def test_add_references_packages_only_regular_markdown(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill_dir = root / "skill"
            refs = skill_dir / "references"
            refs.mkdir(parents=True)
            (refs / "template.md").write_text("Evidence template", encoding="utf-8")
            with zipfile.ZipFile(root / "refs.zip", "w") as archive:
                builder.add_references(archive, ".", skill_dir)
            with zipfile.ZipFile(root / "refs.zip") as archive:
                self.assertIn("references/template.md", archive.namelist())
                self.assertEqual(archive.read("references/template.md").decode(), "Evidence template")

    def test_add_references_rejects_symlink(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill_dir = root / "skill"
            refs = skill_dir / "references"
            refs.mkdir(parents=True)
            outside = root / "outside.md"
            outside.write_text("private", encoding="utf-8")
            (refs / "linked.md").symlink_to(outside)
            with zipfile.ZipFile(root / "refs.zip", "w") as archive:
                with self.assertRaises(SystemExit):
                    builder.add_references(archive, ".", skill_dir)

    def test_frontmatter_accepts_agency_optional_listing_metadata(self):
        text = (
            "---\nname: test-skill\n"
            "description: A sufficiently descriptive test skill for package validation.\n"
            "summary: A concise summary for a marketplace listing.\n"
            "version: 0.2.0\ntags:\n  - research\n  - evidence\n"
            "keywords:\n  - source review\nuse_cases:\n  - Compare source claims\n"
            "---\n# Test skill\nInstructions."
        )
        self.assertEqual(builder.validate_skill_text(text, "SKILL.md"), "test-skill")

    def test_frontmatter_rejects_duplicate_and_unknown_fields(self):
        for text in (
            "---\nname: one\nname: two\ndescription: A sufficiently descriptive test skill.\n---\nbody",
            "---\nname: one\ndescription: A sufficiently descriptive test skill.\nextra: nope\n---\nbody",
            "---\nname: one\ndescription: |\n  folded description\n---\nbody",
        ):
            with self.subTest(text=text), self.assertRaises(SystemExit):
                builder.validate_skill_text(text, "SKILL.md")

    def test_verify_package_accepts_valid_root_skill(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "valid.zip"
            write_skill(Path(temp) / "SKILL.md")
            with zipfile.ZipFile(path, "w") as archive:
                archive.write(Path(temp) / "SKILL.md", "SKILL.md")
            builder.verify_package(path, 1, require_root_skill=True)

    def test_standalone_package_rejects_nested_skill(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "nested.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("skill/SKILL.md", "---\nname: test-skill\ndescription: A sufficiently descriptive test skill for validation.\n---\nBody")
            with self.assertRaises(SystemExit):
                builder.verify_package(path, 1, require_root_skill=True)

    def test_verify_package_rejects_missing_skill_and_binary(self):
        with tempfile.TemporaryDirectory() as temp:
            missing = Path(temp) / "missing.zip"
            with zipfile.ZipFile(missing, "w") as archive:
                archive.writestr("README.md", "No skill here")
            with self.assertRaises(SystemExit):
                builder.verify_package(missing, 1)
            binary = Path(temp) / "binary.zip"
            with zipfile.ZipFile(binary, "w") as archive:
                archive.writestr("SKILL.md", "---\nname: test-skill\ndescription: A sufficiently descriptive test skill for validation.\n---\nBody")
                archive.writestr("payload.bin", b"not text")
            with self.assertRaises(SystemExit):
                builder.verify_package(binary, 1)

    def test_verify_package_rejects_duplicate_skill_names(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "duplicate.zip"
            skill = "---\nname: duplicate-skill\ndescription: A sufficiently descriptive test skill for validation.\n---\nInstructions."
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("one/SKILL.md", skill)
                archive.writestr("two/SKILL.md", skill)
            with self.assertRaises(SystemExit):
                builder.verify_package(path, 2)

    def test_verify_package_rejects_oversized_uncompressed_archive(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "large.zip"
            with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_STORED) as archive:
                archive.writestr("SKILL.md", "---\nname: test-skill\ndescription: A sufficiently descriptive test skill for validation.\n---\nBody")
                archive.writestr("large.md", b"x" * (builder.MAX_UNCOMPRESSED_BYTES + 1))
            with self.assertRaises(SystemExit):
                builder.verify_package(path, 1)

    def test_zip_members_are_deterministic(self):
        payload = b"stable package content"
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            hashes = []
            for filename in ("one.zip", "two.zip"):
                path = root / filename
                with zipfile.ZipFile(path, "w") as archive:
                    builder.add_bytes(archive, "README.md", payload)
                hashes.append(hashlib.sha256(path.read_bytes()).hexdigest())
            self.assertEqual(hashes[0], hashes[1])


if __name__ == "__main__":
    unittest.main()
