"""Add public topic hubs to the MyST sitemap after both versions are built, and the date when
the text of each entry last changed (latex/tools/dates.py)."""

import argparse
import re
from html import unescape
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from pages import SITE_URL, SUBJECT_HUBS, Tree, msc, url

import dates  # latex/tools/dates.py: pages.py has put its folder on the path
import layout

NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"')

ROBOTS = re.compile(r'<meta\b(?=[^>]*\bname="robots")[^>]*\bnoindex\b', re.I)


def hub_paths(tree):
    yield from ("/msc/", "/latex/", "/proof-tree/", "/proof-tree/main/", "/depgraph/", "/atlas/")
    missing = SUBJECT_HUBS - tree.node.keys()
    if missing:
        raise ValueError(f"Unknown MSC2020 subject hubs: {', '.join(sorted(missing))}")
    for code in tree.node:
        if code == msc.ROOT or code in tree.entries:
            continue
        if tree.is_hub(code):
            yield url(code)


def changes():
    """The date when the text of each entry, introduction and the guide last changed, by path."""
    changed = dates.modified()
    pages = {f"/{layout.myst_slug(stem)}": layout.myst_rel(stem) for stem in layout.stems()
             if stem != layout.FRONT}
    pages["/guide/"] = "myst/guide.md"
    return {path: changed[source] for path, source in pages.items() if source in changed}


def update(site, paths, changed=None):
    sitemap = site / "sitemap.xml"
    xml = ET.parse(sitemap)
    root = xml.getroot()
    if root.tag != f"{{{NS}}}urlset":
        raise ValueError(f"Expected a sitemap URL set in {sitemap}")
    urls = {node.text for node in root.iter(f"{{{NS}}}loc")}
    for path in sorted(set(paths)):
        address = SITE_URL + path
        if address in urls:
            continue
        if not (site / path.strip("/") / "index.html").is_file():
            raise FileNotFoundError(f"Missing sitemap destination {path}")
        item = ET.SubElement(root, f"{{{NS}}}url")
        ET.SubElement(item, f"{{{NS}}}loc").text = address
        urls.add(address)
    if any(not location or not location.startswith(SITE_URL + "/")
           or urlsplit(location).query or urlsplit(location).fragment for location in urls):
        raise ValueError("The sitemap must contain only canonical ModernMath URLs")
    for location in sorted(urls):
        relative = urlsplit(location).path.lstrip("/")
        page = site / relative
        if location.endswith("/"):
            page /= "index.html"
        head = page.read_text(encoding="utf-8").partition("</head>")[0]
        if list(map(unescape, CANONICAL.findall(head))) != [location]:
            raise ValueError(f"Sitemap destination has a different canonical URL: {location}")
        if ROBOTS.search(head):
            raise ValueError(f"Sitemap destination is marked noindex: {location}")
    for item in root.iter(f"{{{NS}}}url"):
        day = (changed or {}).get(item.find(f"{{{NS}}}loc").text.removeprefix(SITE_URL))
        if day:
            found = item.find(f"{{{NS}}}lastmod")
            (ET.SubElement(item, f"{{{NS}}}lastmod") if found is None else found).text = day
    ET.register_namespace("", NS)
    ET.indent(xml, space="  ")
    with open(sitemap, "wb") as f:  # a binary file, so that ElementTree writes "\n" as it is
        xml.write(f, encoding="utf-8", xml_declaration=True)
    dated = sum(1 for _ in root.iter(f"{{{NS}}}lastmod"))
    print(f"Wrote {len(urls)} canonical URLs to {sitemap}, {dated} with the date of their last change")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    site = parser.parse_args().site
    guide = {"/" + page.parent.relative_to(site).as_posix() + "/"
             for page in (site / "bologna").rglob("index.html")}
    update(site, set(hub_paths(Tree())) | guide, changes())
