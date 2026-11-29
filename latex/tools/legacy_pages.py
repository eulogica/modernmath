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
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
SAME = ["index.html", "graph.html", "tags.html", "dep_graph_document.html"]


def page(label):
    return label.replace(":", "-") + ".html"


def forward(path, target):
    """A page at path that forwards to target. The #fragment of the old address is
    kept; if target has one of its own, it is used only when the old address has none."""
    path.parent.mkdir(parents=True, exist_ok=True)
    t = html.escape(target, quote=True)
    if "#" in target:
        script = f"location.replace(location.hash ? {target.split('#')[0]!r} + location.hash : {target!r})"
    else:
        script = f"location.replace({target!r} + location.hash)"
    path.write_text(
        "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
        f"<title>Moved to ModernMath</title><link rel=\"canonical\" href=\"{t}\">"
        f"<meta http-equiv=\"refresh\" content=\"0; url={t}\">"
        f"<script>{script}</script></head>"
        f"<body><p>This page is now part of ModernMath: <a href=\"{t}\">{t}</a>.</p></body></html>\n")


def section_pages():
    """The page of the LaTeX version that holds each sectioning label: a section has a
    page of its own, a subsection is an anchor in the page of its section."""
    where = {}
    for f in sorted((SITE / "latex").glob("*.html")):
        for label in re.findall(r'<h[1-6][^>]*\sid="(sec:[^"]+)"', f.read_text(errors="replace")):
            where.setdefault(label, f.name)
    return where


def section_target(label, where):
    if (SITE / "latex" / page(label)).exists():
        return f"/latex/{page(label)}"
    if label in where:
        return f"/latex/{where[label]}#{label}"
    return None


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
    where = section_pages()
    lost = []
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
                target = section_target(new_label, where)
                if target is None:
                    lost.append(f"{part}: {new_label}")
                    continue
                forward(base / "latex" / page(old_label), target)
                written += 1
        for name in SAME:
            forward(base / "latex" / name, f"/latex/{'' if name == 'index.html' else name}")
        forward(base / "proof-tree" / "index.html", "/proof-tree/")
        forward(base / "proof-tree" / "main" / "index.html", "/proof-tree/main/")
        written += len(SAME) + 2
    print(f"Wrote {written} forwarding pages for the former wikis")
    if lost:
        print("No page of the LaTeX version holds these sections:", ", ".join(lost))
        sys.exit(1)


if __name__ == "__main__":
    main()
