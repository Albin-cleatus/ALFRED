import tempfile
import unittest
from pathlib import Path

from check_docs import check_references, heading_anchors, markdown_text


class DocumentationTests(unittest.TestCase):
    def test_anchors_and_duplicate_headings(self):
        text = "# First look\n## Hello, world!\n## Hello, world!\n## Démo ##\n"
        self.assertEqual(
            heading_anchors(text),
            {"first-look", "hello-world", "hello-world-1", "démo"},
        )

    def test_valid_links_and_fenced_examples(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            docs = root / "docs"
            docs.mkdir()
            (docs / "guide.md").write_text(
                "# Démo\n## More details\n## More details\n", encoding="utf-8",
            )
            (root / "image.png").touch()
            readme = root / "README.md"
            readme.write_text(
                "# Start here\n[Self](#start-here)\n"
                "[Guide](docs/guide.md#d%C3%A9mo)\n"
                "[Second heading](docs/guide.md#more-details-1)\n"
                "![Image](image.png)\n[Web](https://example.com/)\n"
                "~~~markdown\n[Missing](no-file.md)\n## Hidden\n~~~\n",
                encoding="utf-8",
            )
            self.assertNotIn("hidden", heading_anchors(markdown_text(readme)))
            self.assertEqual(check_references(root), (4, []))

    def test_broken_path_and_anchors_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "guide.md").write_text(
                "# Published\n~~~markdown\n## Hidden\n~~~\n",
                encoding="utf-8",
            )
            (root / "README.md").write_text(
                "[Missing file](missing.md)\n[Missing anchor](#absent)\n"
                "[Fenced heading](guide.md#hidden)\n"
                "[Outside](../outside.md)\n",
                encoding="utf-8",
            )
            count, missing = check_references(root)
            self.assertEqual(count, 4)
            self.assertEqual(missing, [
                "README.md: missing.md", "README.md: #absent",
                "README.md: guide.md#hidden", "README.md: ../outside.md",
            ])

    def test_links_with_titles_and_angle_bracket_destinations(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "guide with spaces.md").write_text("# Overview\n", encoding="utf-8")
            (root / "README.md").write_text(
                '[Guide](<guide with spaces.md#overview> "Read the guide")\n'
                '[Guide without title](<guide with spaces.md>)\n'
                "[Broken link](missing.md 'Broken title')\n"
                "[Broken anchor](<guide with spaces.md#missing> (Title))\n"
                '![Broken image](<missing image.png> "Preview")\n',
                encoding="utf-8",
            )
            self.assertEqual(check_references(root), (5, [
                "README.md: missing.md", "README.md: guide with spaces.md#missing",
                "README.md: missing image.png",
            ]))

    def test_exact_path_case_and_angle_destinations(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            docs = root / "Docs"
            docs.mkdir()
            (docs / "Guide with space.md").write_text("# Guide\n", encoding="utf-8")
            (root / "README.md").write_text(
                "[Guide](<Docs/Guide with space.md#guide>)\n"
                '[Guide title](Docs/Guide%20with%20space.md#guide "Read guide")\n'
                "[Incorrect folder](docs/Guide%20with%20space.md)\n"
                "[Incorrect file](Docs/guide%20with%20space.md)\n",
                encoding="utf-8",
            )
            self.assertEqual(check_references(root), (4, [
                "README.md: docs/Guide%20with%20space.md",
                "README.md: Docs/guide%20with%20space.md",
            ]))

    def test_reference_style_destinations(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "guide with space.md").write_text("# Guide\n", encoding="utf-8")
            (root / "README.md").write_text(
                "[Read][guide]\n![Example][image]\n[unused][]\n"
                "[guide]: <guide with space.md#guide> \"Guide\"\n"
                "[image]: missing.png\n"
                "[unused]: <guide with space.md#absent>\n"
                "[external]: https://example.com/\n"
                "[^1]: Footnote prose.\n"
                "```markdown\n[example]: missing.md\n```\n",
                encoding="utf-8",
            )
            self.assertEqual(check_references(root), (3, [
                "README.md: missing.png",
                "README.md: guide with space.md#absent",
            ]))


if __name__ == "__main__":
    unittest.main()
