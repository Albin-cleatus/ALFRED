"""Verify local Markdown links, images, reference destinations and heading anchors."""
from pathlib import Path
import os
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(
    r"!?\[[^\]\n]+\]\((<[^>\n]+>|[^\s)]+)"
    r"(?:[ \t]+(?:\"[^\"\n]*\"|'[^'\n]*'|\([^)\n]*\)))?[ \t]*\)"
)
REFERENCE = re.compile(
    r"^ {0,3}\[(?!\^)[^\]\n]+\]:[ \t]*(<[^>\n]+>|[^\s]+)"
    r"(?:[ \t]+(?:\"[^\"\n]*\"|'[^'\n]*'|\([^\)\n]*\)))?[ \t]*$",
    re.M,
)
HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)\s*$", re.M)
FENCE = re.compile(r"^ {0,3}(?:`{3,}|~{3,})")


def markdown_text(path):
    """Exclude fenced examples so their links and headings cannot satisfy checks."""
    kept = []
    fence = None
    for line in path.read_text(encoding="utf-8").splitlines():
        match = FENCE.match(line)
        if fence:
            if (match and match.group().strip()[0] == fence[0]
                    and len(match.group().strip()) >= len(fence)
                    and not line[match.end():].strip()):
                fence = None
        elif match:
            fence = match.group().strip()
        else:
            kept.append(line)
    return "\n".join(kept)


def heading_anchors(text):
    anchors = set()
    for match in HEADING.finditer(text):
        heading = re.sub(r"[ \t]+#+$", "", match.group(1))
        # GitHub-style slugs for the ATX headings used in the preview.
        base = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        slug = base
        suffix = 1
        while slug in anchors:
            slug = f"{base}-{suffix}"
            suffix += 1
        anchors.add(slug)
    return anchors


def exact_local_target(root, doc, path):
    # Check the case of each path component even on a case-insensitive
    # filesystem. GitHub serves the tree using its committed spelling.
    candidate = Path(os.path.normpath(doc.parent / unquote(path))) if path else doc
    if not candidate.is_relative_to(root):
        return None
    current = root
    for part in candidate.relative_to(root).parts:
        if not current.is_dir() or part not in {entry.name for entry in current.iterdir()}:
            return None
        current = current / part
    resolved = current.resolve()
    return resolved if resolved.is_relative_to(root) and resolved.exists() else None


def check_references(root):
    root = root.resolve()
    count = 0
    missing = []
    for doc in sorted(root.rglob("*.md")):
        if ".git" in doc.relative_to(root).parts:
            continue
        content = markdown_text(doc)
        # Validate declared reference destinations as well as inline links.
        # Unused definitions are still checked, since they may later be reused.
        for match in list(LINK.finditer(content)) + list(REFERENCE.finditer(content)):
            url = match.group(1)
            if url.startswith("<") and url.endswith(">"):
                url = url[1:-1]
            value = urlsplit(url)
            if value.scheme or value.netloc or not (value.path or value.fragment):
                continue
            target = exact_local_target(root, doc, value.path)
            count += 1
            if target is None:
                missing.append(f"{doc.relative_to(root)}: {url}")
                continue
            if (value.fragment and target.suffix.lower() == ".md"
                    and unquote(value.fragment) not in heading_anchors(markdown_text(target))):
                missing.append(f"{doc.relative_to(root)}: {url}")
    return count, missing


def main():
    count, missing = check_references(ROOT)
    for error in missing:
        print(error)
    if missing:
        raise SystemExit(f"FAIL: {len(missing)} missing/out-of-tree references")
    print(f"PASS: {count} local documentation references checked (not runtime tests).")


if __name__ == "__main__":
    main()
