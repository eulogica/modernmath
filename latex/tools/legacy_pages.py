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
  an anchor that left a page when its entry was split (legacy/split-pages.tsv)

It also writes /404.html, which GitHub Pages shows for an address with no page.

Usage: python3 latex/tools/legacy_pages.py SITE    (the folder the workflow publishes)
"""

import html
import json
import re
import sys
from pathlib import Path

from layout import SITE as ORIGIN

ROOT = Path(__file__).resolve().parents[2]
SAME = ["index.html", "graph.html", "tags.html", "dep_graph_document.html"]


def page(label):
    return label.replace(":", "-") + ".html"


def page_file(site, address):
    path = site / address.strip("/")
    return path if address.endswith(".html") else path / "index.html"


def forward(path, target):
    """A page at path that forwards to target. The #fragment of the old address is
    kept; if target has one of its own, it is used only when the old address has none."""
    path.parent.mkdir(parents=True, exist_ok=True)
    address, separator, fragment = target.partition("#")
    if address.endswith("/index.html"):
        address = address.removesuffix("index.html")
    elif not address.endswith((".html", "/")):
        address += "/"
    canonical = ORIGIN + address
    target = canonical + separator + fragment
    t = html.escape(target, quote=True)
    if separator:
        script = f"location.replace(location.hash ? {canonical!r} + location.hash : {target!r})"
    else:
        script = f"location.replace({canonical!r} + location.hash)"
    path.write_text(
        "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
        f"<title>Moved to ModernMath</title><link rel=\"canonical\" href=\"{html.escape(canonical, quote=True)}\">"
        f"<meta http-equiv=\"refresh\" content=\"0; url={t}\">"
        f"<script>{script}</script></head>"
        f"<body><p>This page is now part of ModernMath: <a href=\"{t}\">{t}</a>.</p></body></html>\n",
        encoding="utf-8", newline="\n")


def section_pages(site):
    """The page of the LaTeX version that holds each sectioning label: a section has a
    page of its own, a subsection is an anchor in the page of its section."""
    where = {}
    for f in sorted((site / "latex").glob("*.html")):
        for label in re.findall(r'<h[1-6][^>]*\sid="(sec:[^"]+)"', f.read_text(encoding="utf-8", errors="replace")):
            where.setdefault(label, f.name)
    return where


def section_target(site, label, where):
    if (site / "latex" / page(label)).exists():
        return f"/latex/{page(label)}"
    if label in where:
        return f"/latex/{where[label]}#{label}"
    return None


def merged_labels():
    """Old label -> the label that holds it now (legacy/merged-labels.tsv), with chains
    followed to their end."""
    merged = {}
    table = ROOT / "legacy" / "merged-labels.tsv"
    if table.exists():
        for line in table.read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or not line.strip():
                continue
            old, new = line.split("\t")[:2]
            merged[old.strip()] = new.strip()
    for old in list(merged):
        seen = {old}
        while merged[old] in merged and merged[old] not in seen:
            seen.add(merged[old])
            merged[old] = merged[merged[old]]
    return merged


def ids_of(site, address):
    """The ids of the page at an address of the site ("/latex/x.html", "/area/page"),
    or None if there is no such page."""
    path = page_file(site, address)
    if not path.exists():
        return None
    return set(re.findall(r'\sid="([^"]+)"', path.read_text(encoding="utf-8", errors="replace")))


def settled(site, new, merged):
    """new, or, when its #fragment names a section that is no longer on its page (as when
    a Proofs section is folded into the statements it proves), the fragment of the label
    that now holds that section (legacy/merged-labels.tsv), or else the page itself."""
    if "#" not in new:
        return new
    address, fragment = new.split("#", 1)
    ids = ids_of(site, address)
    if ids is None or fragment in ids:
        return new
    label = fragment if ":" in fragment else fragment.replace("-", ":", 1)
    holder = merged.get(label)
    if holder:
        for anchor in (holder, holder.replace(":", "-")):
            if anchor in ids:
                return f"{address}#{anchor}"
    return address


def final_target(old, rules):
    """Follow forwarding rules to the content page, preserving a specified fragment."""
    seen = {old}
    address, _, fragment = rules[old].partition("#")
    while address.rstrip("/") in rules:
        key = address.rstrip("/")
        if key in seen:
            raise ValueError(f"Forwarding cycle at {key}")
        seen.add(key)
        address, _, next_fragment = rules[key].partition("#")
        fragment = fragment or next_fragment
    return f"{address}#{fragment}" if fragment else address


def moved_pages(site):
    """MyST pages that left their part or were removed, and pages of the LaTeX version
    whose section became a subsection of another: legacy/moved-pages.tsv. An old address
    ending in .html is a file; any other is a folder, whose index.html forwards. A target
    whose section has since left its page is settled() through legacy/merged-labels.tsv."""
    table = ROOT / "legacy" / "moved-pages.tsv"
    merged = merged_labels()
    rules = {}
    if table.exists():
        for line in table.read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or not line.strip():
                continue
            old, new = line.split("\t")
            if not page_file(site, old).exists():  # a current page takes precedence
                rules[old.rstrip("/")] = new
    for old in rules:
        forward(page_file(site, old), settled(site, final_target(old, rules), merged))
    return len(rules)


SPLIT = ('<script>document.addEventListener("DOMContentLoaded",function(){{'
         'var h=decodeURIComponent(location.hash.slice(1));'
         'if(h&&!document.getElementById(h))location.replace({target}+location.hash)}})</script>')


def split_pages(site):
    """Entries that were split: legacy/split-pages.tsv gives a page that still exists and
    the page that now holds part of what it held. A visit to the first page whose
    #fragment is not on it goes on to the second, keeping the fragment, so that links to
    the statements that moved keep working. The script only reads the page and changes
    the address, never the page itself, so the MyST pages still hydrate."""
    table = ROOT / "legacy" / "split-pages.tsv"
    count = 0
    if not table.exists():
        return count
    for line in table.read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        old, new = line.split("\t")
        path = page_file(site, old)
        if not path.exists():
            continue
        if not new.endswith((".html", "/")):
            new += "/"
        script = SPLIT.format(target=json.dumps(new))
        text = path.read_text(encoding="utf-8")
        if script in text:
            continue
        head = text.find("</head>")
        if head < 0:
            continue
        path.write_text(text[:head] + script + text[head:], encoding="utf-8", newline="\n")
        count += 1
    return count


NOT_FOUND = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found: ModernMath</title><link rel="icon" type="image/svg+xml" href="/latex/images/modernmath/icon.svg">
<style>body{font:17px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;color:#18212b;max-width:40em;margin:4em auto;padding:0 1.2em}
a{color:#1f55c8}h1{font-size:1.6em;margin-bottom:.4em}li{margin:.3em 0}code{font-size:.95em}
img.art{display:block;width:100%;height:auto;border-radius:10px;margin:0 0 1.6em;
box-shadow:0 1px 2px rgba(1,44,104,.08),0 10px 28px -14px rgba(1,44,104,.35)}</style></head>
<body><img class="art" src="/latex/images/modernmath/art/not-found.jpg" width="900" height="600"
alt="An open book from which a navy M rises with a leafy tree, among geometric sketches, a compass and a pen.">
<h1>Page not found</h1>
<p>There is no page of <a href="/">ModernMath</a> at <code id="address"></code>.</p>
<p>The pages of the former wikis (topologicaldynamics.org, borelcomplexity.org,
polishgroups.org, orderedalgebra.org and cstaralgebras.org) are now in the areas of
ModernMath, under modernmath.com/<i>area</i>/; the pages that were at
modernmath.com/<i>part</i>/ forward to their new addresses, and the tags of the former
wikis now name the same items in the LaTeX version.</p>
<ul>
<li><a href="/">The front page</a>, with the areas and the map of ModernMath</li>
<li><a href="/latex/">The LaTeX version</a>, and <a href="/latex/tags.html">the list of all tags</a>, where a tag can be looked up</li>
<li><a href="/proof-tree/">The interactive proof tree</a></li>
</ul>
<script>document.getElementById("address").textContent=location.pathname</script>
</body></html>
"""


def main(site):
    if not (site / "404.html").exists():
        (site / "404.html").write_text(NOT_FOUND, encoding="utf-8", newline="\n")
    written = moved_pages(site)
    print(f"Sent the anchors that left {split_pages(site)} split pages on to their new pages")
    where = section_pages(site)
    in_sources = {l for f in (ROOT / "latex" / "entries").rglob("*.tex")
                  for l in re.findall(r"\\label\{([^}]+)\}", f.read_text(encoding="utf-8"))}
    lost = []
    for table in sorted((ROOT / "legacy").glob("*.tsv")):
        if table.name in ("moved-pages.tsv", "merged-labels.tsv", "split-pages.tsv"):
            continue
        part = table.stem
        base = site / part
        for line in table.read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or not line.strip():
                continue
            old_tag, new_tag, old_label, new_label = line.split("\t")
            forward(base / "latex" / "tag" / f"{old_tag}.html", f"/latex/tag/{new_tag}.html")
            written += 1
            if old_label.startswith("sec:"):
                target = section_target(site, new_label, where)
                if target is None and new_label in in_sources:
                    lost.append(f"{part}: {new_label}")
                    continue
                if target is None:  # a section removed for good: its tag page says so
                    target = f"/latex/tag/{new_tag}.html"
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
    main(Path(sys.argv[1]))
