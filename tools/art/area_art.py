"""Draw the banner and the social card of every area of ModernMath.

For each area of latex/tools/layout.py (PARTS) this writes, in images/modernmath/art/areas/:

* <slug>-banner.svg and <slug>-banner-dark.svg: the banner under the title of the
  area's introduction on the MyST site, like a chapter opener: the area's code in
  MSC2020 in large numerals, and a network of nodes in the colours of the logo, drawn
  from a seed made of the code, so that each area has its own and the same each time;
* <slug>-card.jpg (1200 by 630 pixels): the picture of links to the area's pages
  (og:image), the emblem of ModernMath with its name and the area's title.

myst/tools/site_map.py puts the banners under the titles at build time and
myst/tools/head_tags.py gives the cards to the area's pages; an area without these
files simply has no banner on its introduction and the card of the front page. The page of
each area in the tree of ModernMath (/msc/46-XX/) has the same banner; msc/tools/pages.py draws
that of an area that is not in PARTS yet with banner(). Run this script again
when an area is added or renamed. The banners need only Python; the cards are drawn
in Chrome through Playwright (pip install playwright; set CHROME to use an installed
Chrome) with the fonts Crimson Text and Inter, from images/modernmath/art/emblem.jpg (the uncropped picture of the banner of
the front page, which social-card.jpg also shows).

Usage: python3 tools/art/area_art.py [--banners-only]
"""

import math
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "latex" / "tools"))
import layout  # noqa: E402  (latex/tools/layout.py)

OUT = ROOT / "images" / "modernmath" / "art" / "areas"
NAVY, GREEN = "#012c68", "#098a4d"
W, H = 1600, 300
SERIF = "'Palatino Linotype', Palatino, 'Book Antiqua', 'Crimson Text', 'Times New Roman', serif"
SANS = "Inter, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"

THEMES = {
    "light": dict(ground="#fbf6ea", border="#ece3cf", number=NAVY, label="#5a6472",
                  code=GREEN, blue="#3d72b8", green="#4f9a5c", line="#9fb3cf",
                  line2="#a9c8a3", halo=0.16),
    "dark": dict(ground="#0b1d38", border="#1b3256", number="#e2e8f0", label="#9fb0c6",
                 code="#3fb37a", blue="#6f9fe0", green="#5cc07f", line="#33507a",
                 line2="#2f6650", halo=0.22),
}


def network(code):
    """Nodes and edges of the area's network, the same for every run."""
    rng = random.Random(f"modernmath-{code}")
    nodes = []
    tries = 0
    while len(nodes) < 46 and tries < 5000:
        tries += 1
        x, y = rng.uniform(500, 1560), rng.uniform(26, H - 26)
        if all(math.hypot(x - a, y - b) > 58 for a, b, _, _ in nodes):
            # blue on the left, green on the right, as in the artwork, with a ragged border
            blue = x < 880 + rng.uniform(0, 260)
            nodes.append((x, y, rng.choice([3.2, 4, 4.8, 6, 7.5]), blue))
    edges = set()
    for i, (x, y, _, _) in enumerate(nodes):
        near = sorted(range(len(nodes)), key=lambda j: math.hypot(nodes[j][0] - x, nodes[j][1] - y))
        for j in near[1:1 + rng.choice([2, 2, 3])]:
            edges.add((min(i, j), max(i, j)))
    return nodes, sorted(edges)


def banner(code, title, theme):
    t = THEMES[theme]
    nodes, edges = network(code)
    lines = "".join(
        f'<line x1="{nodes[i][0]:.0f}" y1="{nodes[i][1]:.0f}" x2="{nodes[j][0]:.0f}" '
        f'y2="{nodes[j][1]:.0f}" stroke="{t["line"] if nodes[i][3] and nodes[j][3] else t["line2"]}"/>'
        for i, j in edges)
    dots = "".join(
        f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r * 2.3:.1f}" fill="{t["blue"] if b else t["green"]}" '
        f'opacity="{t["halo"]}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" '
        f'fill="{t["blue"] if b else t["green"]}"/>' for x, y, r, b in nodes)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">
<title>{title}: the area {code}-XX of MSC2020</title>
<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0.28" stop-color="#fff" stop-opacity="0"/>
<stop offset="0.5" stop-color="#fff" stop-opacity="1"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{t["ground"]}"/>
<g mask="url(#m)"><g stroke-width="1.7" opacity="0.8">{lines}</g>{dots}</g></g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="21" fill="none" stroke="{t["border"]}" stroke-width="2"/>
<text x="74" y="214" font-family="{SERIF}" font-size="178" font-weight="600" fill="{t["number"]}">{code}</text>
<rect x="318" y="104" width="4" height="104" fill="{t["code"]}"/>
<text x="346" y="146" font-family="{SANS}" font-size="27" letter-spacing="3" fill="{t["label"]}">MSC2020</text>
<text x="346" y="196" font-family="{SANS}" font-size="38" font-weight="600" fill="{t["code"]}">{code}-XX</text>
</svg>
"""


CARD = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{{margin:0}}
.card{{width:1200px;height:630px;position:relative;overflow:hidden;background:#fef6e9;font-family:"Crimson Text",serif}}
.art{{position:absolute;left:-200px;top:-77px;width:1168px;height:784px;background:url({art}) no-repeat}}
.fade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(254,246,233,0) 0,rgba(254,246,233,0) 560px,#fef6e9 700px)}}
.text{{position:absolute;left:650px;top:0;bottom:0;width:500px;display:flex;flex-direction:column;justify-content:center}}
.mm{{font-family:Inter,sans-serif;font-size:24px;letter-spacing:.14em;color:#012c68;font-weight:600;text-transform:uppercase}}
h1{{margin:14px 0 0;font-weight:600;font-size:{size}px;line-height:1.06;color:#012c68}}
.rule{{width:84px;height:3px;background:#098a4d;margin:26px 0 20px}}
.code{{font-family:Inter,sans-serif;font-size:24px;color:#2b3a4f}}
.url{{margin-top:22px;font-family:Inter,sans-serif;font-size:21px;letter-spacing:.04em;color:#098a4d;font-weight:600}}
</style></head><body><div class="card"><div class="art"></div><div class="fade"></div>
<div class="text"><div class="mm">ModernMath</div><h1>{title}</h1><div class="rule"></div>
<div class="code">The area {code}-XX of MSC2020</div><div class="url">modernmath.com/{slug}</div></div></div></body></html>"""


def cards(areas):
    from playwright.sync_api import sync_playwright  # only the cards need it
    art = (ROOT / "images" / "modernmath" / "art" / "emblem.jpg").as_uri()
    page_file = OUT / "_card.html"
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROME"),
                                    args=["--allow-file-access-from-files"])
        page = browser.new_page(viewport={"width": 1200, "height": 630})
        for code, slug, title in areas:
            size = 62 if len(title) < 24 else 52 if len(title) < 38 else 46
            page_file.write_text(CARD.format(art=art, title=title, code=code, slug=slug, size=size),
                                 encoding="utf-8", newline="\n")
            page.goto(page_file.as_uri())
            page.wait_for_timeout(250)
            png = OUT / f"{slug}-card.png"
            page.locator(".card").screenshot(path=str(png))
            from PIL import Image
            Image.open(png).convert("RGB").save(OUT / f"{slug}-card.jpg", "JPEG", quality=86,
                                                optimize=True, progressive=True)
            png.unlink()
        browser.close()
    page_file.unlink()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    areas = [(folder[:2], folder[3:], title) for folder, title, _ in layout.PARTS]
    for code, slug, title in areas:
        for theme, suffix in (("light", ""), ("dark", "-dark")):
            (OUT / f"{slug}-banner{suffix}.svg").write_text(banner(code, title, theme),
                                                            encoding="utf-8", newline="\n")
    print(f"Drew the banners of {len(areas)} areas")
    if "--banners-only" not in sys.argv:
        cards(areas)
        print(f"Drew the social cards of {len(areas)} areas")


if __name__ == "__main__":
    main()
