"""Unit tests for ALFRED Skills package construction and validation."""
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


class PackageBuilderTests(unittest.TestCase):
    def test_safe_member_accepts_normal_skill_path(self):
        self.assertTrue(builder.safe_member("document-intelligence/SKILL.md"))

    def test_safe_member_rejects_traversal(self):
        self.assertFalse(builder.safe_member("../secret.txt"))
        self.assertFalse(builder.safe_member("a/../../secret.txt"))

    def test_safe_member_rejects_forbidden_filename_characters(self):
        self.assertFalse(builder.safe_member("bad;name.md"))
        self.assertFalse(builder.safe_member("bad$name.md"))
        self.assertFalse(builder.safe_member("-leading.md"))
        self.assertFalse(builder.safe_member("bad\\name.md"))
        self.assertFalse(builder.safe_member("bad:name.md"))

    def test_add_references_packages_only_markdown(self):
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

    def test_verify_package_accepts_valid_skill_zip(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "valid.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr(
                    "SKILL.md",
                    "---\nname: test-skill\ndescription: A sufficiently descriptive test skill for validation.\n---\nInstructions.",
                )
            builder.verify_package(path, 1)

    def test_verify_package_rejects_missing_skill(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "missing.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("README.md", "No skill here")
            with self.assertRaises(SystemExit):
                builder.verify_package(path, 1)

    def test_verify_package_rejects_non_markdown_payload(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "binary.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr(
                    "SKILL.md",
                    "---\nname: test-skill\ndescription: A sufficiently descriptive test skill for validation.\n---\nInstructions.",
                )
                archive.writestr("payload.bin", b"not text")
            with self.assertRaises(SystemExit):
                builder.verify_package(path, 1)

    def test_verify_package_rejects_invalid_frontmatter(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "invalid.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("SKILL.md", "Instructions without metadata")
            with self.assertRaises(SystemExit):
                builder.verify_package(path, 1)

    def test_verify_package_rejects_duplicate_skill_names(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "duplicate.zip"
            skill = "---\nname: duplicate-skill\ndescription: A sufficiently descriptive test skill for validation.\n---\nInstructions."
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("one/SKILL.md", skill)
                archive.writestr("two/SKILL.md", skill)
            with self.assertRaises(SystemExit):
                builder.verify_package(path, 2)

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
