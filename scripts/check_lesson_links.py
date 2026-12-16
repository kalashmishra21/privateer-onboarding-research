#!/usr/bin/env python3
"""Check relative Markdown links in both local lessons without network access."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def main():
    for lesson in sorted((ROOT / "lessons").glob("*.md")):
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", lesson.read_text()):
            link = urlsplit(target)
            if link.scheme or link.netloc or not link.path:
                continue
            path = (lesson.parent / unquote(link.path)).resolve()
            if not path.is_relative_to(ROOT) or not path.is_file():
                raise ValueError(f"{lesson.name}: broken local artifact link {target}")
    print("local lesson artifact links resolve; remote links need human review")


if __name__ == "__main__":
    main()
