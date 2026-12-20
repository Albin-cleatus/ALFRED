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


if __name__ == "__main__":
    unittest.main()
