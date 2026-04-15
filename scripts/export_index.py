#!/usr/bin/env python3
"""Export the inline HTML from website.py into index.html for static hosting."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "website.py"
TARGET = ROOT / "index.html"


def extract_html(text: str) -> str:
    match = re.search(r'HTML\s*=\s*r"""(.*)"""', text, flags=re.DOTALL)
    if not match:
        raise ValueError("Could not find HTML raw string in website.py")
    return match.group(1)


def main() -> int:
    source_text = SOURCE.read_text(encoding="utf-8")
    html = extract_html(source_text)
    TARGET.write_text(html, encoding="utf-8")
    print(f"Exported {TARGET.relative_to(ROOT)} from {SOURCE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # pragma: no cover
        print(f"export_index failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
