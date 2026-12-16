"""Add public topic hubs to the MyST sitemap after both versions are built."""

import argparse
import re
from html import unescape
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from pages import SITE_URL, Tree, msc, url

NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"')

# MSC destinations advertised by ModernMath's subject-domain redirects.
SUBJECT_HUBS = {
    "03B38", "03B70", "03Cxx", "03Dxx", "03E15", "03Exx", "03Fxx", "03G30", "03Gxx",
    "05-XX", "05D10", "05Exx", "06Axx", "08-XX", "08Axx", "13-XX", "14-XX", "18Gxx",
    "20Cxx", "20F65", "22Axx", "26-XX", "28-XX", "37Axx", "46Lxx", "47-XX", "51F30",
    "51M10", "53C20", "55-XX", "58B34", "68Q15", "68Q19", "68T05", "90C25", "92C20",
}


def hub_paths(tree):
    yield from ("/msc/", "/latex/", "/proof-tree/", "/proof-tree/main/", "/depgraph/", "/atlas/")
    missing = SUBJECT_HUBS - tree.node.keys()
    if missing:
        raise ValueError(f"Unknown MSC2020 subject hubs: {', '.join(sorted(missing))}")
    for code, node in tree.node.items():
        if code == msc.ROOT or code in tree.entries:
            continue
        if (node["rank"] == 1 or code in SUBJECT_HUBS
                or tree.entries_under(code) or tree.secondary_of(code)):
            yield url(code)


def update(site, paths):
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
    ET.register_namespace("", NS)
    ET.indent(xml, space="  ")
    xml.write(sitemap, encoding="utf-8", xml_declaration=True)
    print(f"Wrote {len(urls)} canonical URLs to {sitemap}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    update(parser.parse_args().site, hub_paths(Tree()))
