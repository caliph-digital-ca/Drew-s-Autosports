#!/usr/bin/env python3
"""Pre-paste check for blog articles going into the Webflow Blogs "Article" field.

The Blogs Template already renders the post Name as the page's only <h1>,
so the Article rich text must not contain an <h1>. Every image also needs
real alt text.

Usage: python3 tools/check_cms_article.py FILE [FILE ...]
Accepts either a full standalone article (content after </header> inside
<article> is checked) or a raw rich-text HTML fragment.
"""
import re
import sys
from html.parser import HTMLParser


class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.errors = []

    def handle_starttag(self, tag, attrs):
        line = self.getpos()[0]
        if tag == "h1":
            self.errors.append(f"line ~{line}: <h1> found; the template already outputs the H1. Use <h2>.")
        if tag == "img":
            alt = dict(attrs).get("alt")
            if alt is None or not alt.strip():
                self.errors.append(f"line ~{line}: <img> missing alt text")
            elif re.search(r"\[.*\]", alt):
                self.errors.append(f"line ~{line}: <img> alt is still a placeholder: {alt!r}")


def body_for_cms(html: str) -> str:
    """Return the part of the file that is pasted into the CMS Article field."""
    m = re.search(r"<article[^>]*>(.*)</article>", html, re.S | re.I)
    if not m:
        return html  # raw fragment
    inner = m.group(1)
    # The <header> (with its standalone-preview <h1>) is not pasted into the CMS.
    return re.sub(r"<header[^>]*>.*?</header>", "", inner, count=1, flags=re.S | re.I)


def main(paths):
    failed = False
    for path in paths:
        with open(path, encoding="utf-8") as f:
            checker = Checker()
            checker.feed(body_for_cms(f.read()))
        if checker.errors:
            failed = True
            print(f"FAIL {path}")
            for e in checker.errors:
                print(f"  - {e}")
        else:
            print(f"OK   {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
