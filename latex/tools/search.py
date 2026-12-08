#!/usr/bin/env python3
"""The search of ModernMath: one index and one search box for every part of the site.

Writes SITE/search/: index.json, the index; search.js (next to this file), the search box
that every view loads; and index.html (template: search.html, next to this file), the
search page, at /search/?q=... The index is read from the LaTeX sources with
site_map.read(), as the map on the front page, the proof trees, the dependency graphs and
the atlas are, so its statements, numbers and titles are those of both sites. It holds:

  * the statements: label, kind, number, title (TeX as Unicode text, site_map.plain),
    permanent tag (latex/tags), entry, flag (status.py) and whether it is a main result,
    a theorem that no other statement uses (as on the page /proof-tree/main/);
  * the entries: number, title, area, MSC2020 codes (msc/entries.tsv), address on the
    MyST site and page of the LaTeX site, and whether they are Proofs entries;
  * the areas, with their codes, as in latex/tools/layout.py;
  * every class of MSC2020 (msc/MSC_2020.csv), with the number of entries under it.

search.js finds what a query names: every word of the query must begin a word of the
title of a result, or of its name (kind and number, tag, label, code). An exact tag,
label or MSC2020 code comes first. Each result links to every view that shows it: its
page, its tag page, its proof tree, its place in the dependency graph of its area, in the
tree of ModernMath (/msc/) and in the atlas. The search of the MyST site (Ctrl K or
Command K) searches the words of the pages themselves.

Usage:
  python3 latex/tools/search.py SITE      writes SITE/search/
  python3 latex/tools/search.py --check   builds the index and prints what it holds
"""
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "msc" / "tools"))

import layout  # noqa: E402
import site_map  # noqa: E402

FLAG = {"certified": "c", "published": "p", "preprint": "o"}
STRONG = ("theorem", "proposition", "corollary", "lemma", "definition")


def read_tags():
    """label -> permanent tag (latex/tags)."""
    out = {}
    for line in (ROOT / "latex" / "tags").read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) == 2 and not line.startswith("#"):
            out[parts[1]] = parts[0]
    return out


def main_results(src):
    """The theorems that no other statement uses, in its statement or in its proof."""
    kind = {s["label"]: s["kind"] for s in src["statements"]}
    used = set()
    for v, d in src["deps"].items():
        if kind.get(v) in STRONG:
            used.update(u for u in d["statement"] + d["proof"] if u != v)
    return {s["label"] for s in src["statements"] if s["kind"] == "theorem" and s["label"] not in used}


def git_commit():
    out = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True)
    return out.stdout.strip() or "unknown"


def build(src=None, flags=None):
    """The index, as the data of index.json."""
    import msc
    import pages
    src = src or site_map.read(layout.LATEX)
    if flags is None:
        import status
        flags = status.classify(src)
    tags = read_tags()
    mains = main_results(src)

    areas = []
    area_of = {}
    for part, title, _ in layout.PARTS:
        stem = f"{part}/00-about"
        area_of[part] = len(areas)
        intro = next((e for e in src["entries"] if e["file"] == stem), None)
        areas.append([layout.unnumbered(part), title, part[:2] + "-XX", layout.myst_slug(stem),
                      (intro["label"] or "").replace(":", "-") if intro else ""])

    classes = msc.read()
    codes = {e["stem"]: e for e in msc.read_entries(classes)}
    entries = []
    entry_of = {}
    proofs, current = set(), False
    titles = dict(layout.strands())
    for e in src["entries"]:
        if e["file"] in titles:
            current = titles[e["file"]].startswith(layout.PROOFS)
        if layout.is_intro(e["file"]):
            current = False
        elif current:
            proofs.add(e["file"])
    for e in src["entries"]:
        part = layout.part_of(e["file"])
        c = codes.get(e["file"], {})
        entry_of[e["n"]] = len(entries)
        entries.append([e["file"], e["n"], site_map.plain(e["title"]),
                        area_of.get(part, -1), c.get("primary", ""), " ".join(c.get("secondary", [])),
                        layout.myst_slug(e["file"]), (e["label"] or "").replace(":", "-"),
                        1 if layout.is_intro(e["file"]) else 0, 1 if e["file"] in proofs else 0])

    statements = []
    for s in src["statements"]:
        statements.append([s["label"], s["kind"], s["num"], site_map.plain(s["title"]),
                           tags.get(s["label"], ""), entry_of.get(s["section"], -1),
                           FLAG.get(flags.get(s["label"]), ""), 1 if s["label"] in mains else 0])

    # The number of entries under each class: its subject and the classes above it.
    under = {}
    for e in codes.values():
        p = e["primary"]
        for code in (p, p[:3] + "xx", p[:2] + "-XX"):
            under[code] = under.get(code, 0) + 1
    rows = []
    for code, record in classes.items():
        rank = msc.rank_of(code)
        rows.append([code, pages.plain(msc.title(code, record)), 9 if rank is None else rank,
                     under.get(code, 0)])

    return dict(built=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), commit=git_commit()[:7],
                areas=areas, entries=entries, statements=statements, classes=rows)


def write(site, data=None):
    data = data or build()
    out = Path(site) / "search"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")),
                                    encoding="utf-8")
    shutil.copyfile(HERE / "search.js", out / "search.js")
    page = (HERE / "search.html").read_text(encoding="utf-8")
    (out / "index.html").write_text(page, encoding="utf-8")
    return out


def summary(data):
    entries = [e for e in data["entries"] if not e[8]]
    return (f"{len(data['statements'])} statements ({sum(1 for s in data['statements'] if s[3])} with "
            f"titles, {sum(1 for s in data['statements'] if s[7])} main results), {len(entries)} entries, "
            f"{len(data['areas'])} areas, {len(data['classes'])} classes of MSC2020 "
            f"({sum(1 for c in data['classes'] if c[3])} with entries under them)")


def main(argv):
    if argv[:1] == ["--check"]:
        print(summary(build()))
        return
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    data = build()
    out = write(argv[0], data)
    size = (out / "index.json").stat().st_size
    print(f"search: {summary(data)}; index {size // 1024} KiB, in {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
