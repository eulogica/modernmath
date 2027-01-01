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
from collections import Counter, defaultdict
from html.parser import HTMLParser

import page_tags
from layout import SITE as ORIGIN

ROOT = Path(__file__).resolve().parents[2]
SAME = ["index.html", "graph.html", "tags.html", "dep_graph_document.html"]


def page(label):
    return label.replace(":", "-") + ".html"


def page_file(site, address):
    path = site / address.strip("/")
    return path if address.endswith(".html") else path / "index.html"


def forward(path, target, fragment_base=None, old_section=None):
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
    # Put the query before the fragment and preserve incoming fragments. A legacy
    # Proofs page may contain links to either half of a later split. Send explicit
    # fragments through the retained page and let its split manifest route them.
    fragment_base = ORIGIN + fragment_base if fragment_base else canonical
    default_hash = separator + fragment
    script = (
        "var h=location.hash;var oldSection=" + js(old_section) + ";"
        "if(oldSection&&h){try{if(decodeURIComponent(h.slice(1))===oldSection)h=''}catch(e){}}"
        "location.replace((h?" + js(fragment_base) + ":" + js(canonical) + ")"
        "+location.search+(h||" + js(default_hash) + "))"
    )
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
    fragment_bases = {}
    if table.exists():
        for line in table.read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or not line.strip():
                continue
            old, new, *extra = line.split("\t")
            if extra and len(extra) != 1:
                raise ValueError(f"Bad moved-page rule: {line}")
            if extra:
                fragment_bases[old.rstrip("/")] = extra[0]
            if not page_file(site, old).exists():  # a current page takes precedence
                rules[old.rstrip("/")] = new
    for old in rules:
        fragment_base = fragment_bases.get(old)
        if fragment_base and not page_file(site, fragment_base).is_file():
            raise ValueError(f"Missing retained split page: {fragment_base}")
        old_section = None
        if fragment_base:
            slug = old.rsplit("/", 1)[-1].removesuffix(".html")
            old_section = slug.replace("sec-", "sec:", 1) if old.endswith(".html") else "sec-" + slug
        forward(page_file(site, old), settled(site, final_target(old, rules), merged),
                fragment_base, old_section)
    return len(rules)


def js(value):
    """JSON safe to embed in an inline script (including literal </script>)."""
    return json.dumps(value, ensure_ascii=True).replace("<", "\\u003c")


class AnchorIDs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()

    def handle_starttag(self, tag, attrs):
        self.ids.update(v for k, v in attrs if k == "id" and v is not None)


def anchor_counts(path):
    parser = AnchorIDs()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser.ids


SPLIT_MARKER = '<script id="mm-split-anchor-redirect">'
# On an old MyST page this script and SPA_ROUTES may both see one change of address
# (hashchange and popstate, or the router's first replaceState after DOMContentLoaded).
# window.mmSplitTarget, the address this document has already asked for, makes them ask
# for it once; a page restored from the back/forward cache forgets it.
SPLIT = (
    SPLIT_MARKER + '(function(){{var routes={routes};'
    'function follow(){{var h,t;try{{h=decodeURIComponent(location.hash.slice(1))}}'
    'catch(e){{return}}'
    'if(!h||document.getElementById(h)||!Object.prototype.hasOwnProperty.call(routes,h))return;'
    't=routes[h]+location.search+location.hash;'
    'if(window.mmSplitTarget===t)return;window.mmSplitTarget=t;location.replace(t)}}'
    'document.addEventListener("DOMContentLoaded",follow);'
    'window.addEventListener("hashchange",follow);'
    'window.addEventListener("pageshow",function(e){{if(e.persisted)window.mmSplitTarget=null}})}})()</script>'
)


# React Router changes the URL with pushState/replaceState, neither of which emits
# hashchange. Load this tiny shared script into each MyST document so that it
# survives client-side navigation from an entry that has never been split.
SPA_ROUTE_ASSET = "split-anchor-routes.js"
SPA_ROUTE_TAG = f'<script id="mm-spa-split-routes" src="/{SPA_ROUTE_ASSET}" defer></script>'
SPA_ROUTES = r"""
(function () {
    const routes = {routes};
    let pending = false;
    function follow() {
        pending = false;
        let fragment;
        try { fragment = decodeURIComponent(location.hash.slice(1)); }
        catch (_) { return; }
        const path = location.pathname.replace(/\/?$/, "/");
        if (!Object.prototype.hasOwnProperty.call(routes, path)) return;
        const anchors = routes[path];
        if (!Object.prototype.hasOwnProperty.call(anchors, fragment)) return;
        const target = anchors[fragment] + location.search + location.hash;
        if (window.mmSplitTarget === target) return;
        window.mmSplitTarget = target;
        location.replace(target);
    }
    function schedule() {
        if (!pending) {
            pending = true;
            queueMicrotask(follow);
        }
    }
    for (const method of ["pushState", "replaceState"]) {
        const original = history[method];
        history[method] = function (...args) {
            const result = original.apply(this, args);
            schedule();
            return result;
        };
    }
    addEventListener("popstate", schedule);
    addEventListener("hashchange", schedule);
    addEventListener("pageshow", (event) => {
        if (event.persisted) window.mmSplitTarget = null;
    });
    // The router starts from an async module script and may already have changed the
    // address before this deferred script ran.
    schedule();
})();
"""


def install_spa_routes(site, by_page):
    """Expose validated MyST routes across client-side navigations, without body changes."""
    routes = {old: entries for old, entries in by_page.items() if old.endswith("/")}
    if not routes:
        return
    (site / SPA_ROUTE_ASSET).write_text(
        SPA_ROUTES.replace("{routes}", js(routes), 1), encoding="utf-8", newline="\n")
    for path in sorted(site.rglob("index.html")):
        # Distinguish MyST pages from legacy aliases, tag pages and other tools.
        with path.open(encoding="utf-8") as file:
            prefix = file.read(65536)
            head = prefix.find("</head>")
            if 'content="mystmd"' not in (prefix if head < 0 else prefix[:head]):
                continue
            if head >= 0 and SPA_ROUTE_TAG in prefix[:head]:
                continue
            text = prefix + file.read()
        head = text.find("</head>")
        if head < 0:
            raise ValueError(f"Missing </head> in MyST page {path}")
        if SPA_ROUTE_TAG not in text[:head]:
            path.write_text(text[:head] + SPA_ROUTE_TAG + text[head:], encoding="utf-8", newline="\n")


def works_listed(site, address):
    """The keys of the works in the Bibliography of a MyST page, from its data file; None if it has
    none. The page has an anchor only for the first 15 of a longer list, in the order in which it
    cites them: the others come with "Show all", so a source added higher up hides one of them."""
    path = site / (address.strip("/").replace("/", ".") + ".json")
    if not path.is_file():
        return None
    return set(json.loads(path.read_text(encoding="utf-8"))["references"].get("cite", {}).get("order", []))


def split_pages(site):
    """Inject explicit fragment routes; reject stale or ambiguous destinations at build time."""
    table = ROOT / "legacy" / "split-pages.tsv"
    if not table.exists():
        return 0
    by_page = defaultdict(dict)
    counts, works = {}, {}
    for line in table.read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        old, new, anchor = line.split("\t")
        if not new.endswith((".html", "/")):
            new += "/"
        if not old.endswith((".html", "/")):
            old += "/"
        if old == new or not anchor or anchor in by_page[old]:
            raise ValueError(f"Ambiguous split-anchor rule: {line}")
        for address in (old, new):
            if address not in counts:
                path = page_file(site, address)
                if not path.is_file():
                    raise ValueError(f"Missing split page: {address}")
                counts[address], works[address] = anchor_counts(path), works_listed(site, address)
        there, here = counts[old][anchor], counts[new][anchor]
        if anchor.startswith("cite-") and None not in (works[old], works[new]) and here < 2:
            there, here = (anchor.removeprefix("cite-") in works[page] for page in (old, new))
        if there or here != 1:
            raise ValueError(f"Split anchor must be absent at source and unique at destination: {line}")
        by_page[old][anchor] = new
    count = 0
    for old, routes in by_page.items():
        path = page_file(site, old)
        text = path.read_text(encoding="utf-8")
        script = SPLIT.format(routes=js(routes))
        if script in text:
            continue
        if SPLIT_MARKER in text:
            raise ValueError(f"Stale split script in {old}; rebuild from clean HTML")
        head = text.find("</head>")
        if head < 0:
            raise ValueError(f"Missing </head> in {old}")
        path.write_text(text[:head] + script + text[head:], encoding="utf-8", newline="\n")
        count += 1
    install_spa_routes(site, by_page)
    return count


NOT_FOUND = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found: ModernMath</title><link rel="icon" type="image/svg+xml" href="/latex/images/modernmath/icon.svg">
<style>body{font:17px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;color:#18212b;max-width:40em;margin:4em auto;padding:0 1.2em}
a{color:#1f55c8}h1{font-size:1.6em;margin-bottom:.4em}li{margin:.3em 0}code{font-size:.95em}
img.art{display:block;width:100%;height:auto;border-radius:10px;margin:0 0 1.6em;
box-shadow:0 1px 2px rgba(1,44,104,.08),0 10px 28px -14px rgba(1,44,104,.35)}</style></head>
<body><img class="art" src="/latex/images/modernmath/art/not-found.jpg" width="900" height="600"
alt="An open book from which a navy M rises with a leafy tree, among geometric sketches, a compass, and a pen.">
<h1>Page not found</h1>
<p>There is no page of <a href="/">ModernMath</a> at <code id="address"></code>.</p>
<p>The pages of the former wikis (topologicaldynamics.org, borelcomplexity.org,
polishgroups.org, orderedalgebra.org, and cstaralgebras.org) are now in the areas of
ModernMath, under modernmath.com/<i>area</i>/; the pages that were at
modernmath.com/<i>part</i>/ forward to their new addresses, and the tags of the former
wikis now name the same items in the LaTeX version.</p>
<ul>
<li><a href="/">The front page</a>, with the areas of ModernMath</li>
<li><a href="/latex/">The LaTeX version</a>, and <a href="/latex/tags.html">the list of all tags</a>, where a tag can be looked up</li>
<li><a href="/proof-tree/">The interactive proof tree</a></li>
<li><a href="/privacy/">Privacy</a></li>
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
    # A page has a tag with its code and keyword, where its four-character tag forwards: send
    # the readers of its older addresses straight there.
    tag_of_page = page_tags.current()
    for table in sorted((ROOT / "legacy").glob("*.tsv")):
        if table.name in ("moved-pages.tsv", "merged-labels.tsv", "split-pages.tsv", "page-tags.tsv"):
            continue
        part = table.stem
        base = site / part
        for line in table.read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or not line.strip():
                continue
            old_tag, new_tag, old_label, new_label = line.split("\t")
            new_tag = tag_of_page.get(new_label, new_tag)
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
