#!/usr/bin/env python3
"""Pages that forward the addresses of the former wikis to ModernMath.

Each former wiki had its own domain, which now redirects to modernmath.com/<part>/
keeping the path (MERGE-PLAN.md). The MyST pages of a part keep their address under
that path; the LaTeX version and the proof tree are now one for the whole
encyclopaedia, at /latex/ and /proof-tree/. For every address of a former wiki's
LaTeX version and proof tree, this script writes a page at /<part>/... that forwards
to the new address, keeping the #fragment:

  /<part>/latex/tag/<old tag>.html   ->  /latex/tag/<new tag>.html   (legacy/<part>.tsv)
  /<part>/latex/<section page>.html  ->  /latex/<its page now>.html
  /<part>/latex/, graph, tags, ...   ->  the same page of /latex/
  /<part>/proof-tree/, /main/        ->  /proof-tree/, /proof-tree/main/
  a MyST page that moved to another part or was removed (legacy/moved-pages.tsv)

Usage: python3 latex/tools/legacy_pages.py SITE    (the folder the workflow publishes)
"""

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
SAME = ["index.html", "graph.html", "tags.html", "dep_graph_document.html"]


def page(label):
    return label.replace(":", "-") + ".html"


def forward(path, target):
    path.parent.mkdir(parents=True, exist_ok=True)
    t = html.escape(target, quote=True)
    path.write_text(
        "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
        f"<title>Moved to ModernMath</title><link rel=\"canonical\" href=\"{t}\">"
        f"<meta http-equiv=\"refresh\" content=\"0; url={t}\">"
        f"<script>location.replace({target!r} + location.hash)</script></head>"
        f"<body><p>This page is now part of ModernMath: <a href=\"{t}\">{t}</a>.</p></body></html>\n")


def moved_pages():
    """MyST pages that left their part or were removed: legacy/moved-pages.tsv."""
    written = 0
    table = ROOT / "legacy" / "moved-pages.tsv"
    if table.exists():
        for line in table.read_text().splitlines():
            if line.startswith("#") or not line.strip():
                continue
            old, new = line.split("\t")
            target = SITE / old.strip("/") / "index.html"
            if target.exists():  # a page of the encyclopaedia has this address again
                continue
            forward(target, new)
            written += 1
    return written


def main():
    written = moved_pages()
    for table in sorted((ROOT / "legacy").glob("*.tsv")):
        if table.name == "moved-pages.tsv":
            continue
        part = table.stem
        base = SITE / part
        for line in table.read_text().splitlines():
            if line.startswith("#") or not line.strip():
                continue
            old_tag, new_tag, old_label, new_label = line.split("\t")
            forward(base / "latex" / "tag" / f"{old_tag}.html", f"/latex/tag/{new_tag}.html")
            written += 1
            if old_label.startswith("sec:"):
                forward(base / "latex" / page(old_label), f"/latex/{page(new_label)}")
                written += 1
        for name in SAME:
            forward(base / "latex" / name, f"/latex/{'' if name == 'index.html' else name}")
        forward(base / "proof-tree" / "index.html", "/proof-tree/")
        forward(base / "proof-tree" / "main" / "index.html", "/proof-tree/main/")
        written += len(SAME) + 2
    print(f"Wrote {written} forwarding pages for the former wikis")


if __name__ == "__main__":
    main()
