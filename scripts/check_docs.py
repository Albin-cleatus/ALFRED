"""Verify local Markdown links and images in the documentation preview."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]\n]+\]\(([^\s)]+)\)")


def main():
    count = 0
    missing = []
    for doc in sorted(ROOT.rglob("*.md")):
        if ".git" in doc.parts:
            continue
        text = re.sub(r"```.*?```", "", doc.read_text(encoding="utf-8"), flags=re.S)
        for match in LINK.finditer(text):
            value = urlsplit(match.group(1))
            if value.scheme or value.netloc or not value.path:
                continue
            target = (doc.parent / unquote(value.path)).resolve()
            count += 1
            if not target.is_relative_to(ROOT) or not target.exists():
                missing.append(f"{doc.relative_to(ROOT)}: {match.group(1)}")
    for error in missing:
        print(error)
    if missing:
        raise SystemExit(f"FAIL: {len(missing)} missing/out-of-tree references")
    print(f"PASS: {count} local documentation references checked (not runtime tests).")


if __name__ == "__main__":
    main()
