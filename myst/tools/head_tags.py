"""Complete the <head> of the pages that mystmd builds, after `myst build --html`.

mystmd gives a page the picture for links to it (og:image) only as a path within the
site, and gives no description, no address and no card type, so most platforms show
links to ModernMath without its picture. Run on the published folder right after the
MyST build (before the LaTeX version and the other parts are added to it), this script
gives every MyST page:

* og:image (and image) as a full address: the page's own picture where mystmd chose
  one; otherwise, on the pages of an area, the area's card
  (images/modernmath/art/areas/<area>-card.jpg, drawn by tools/art/area_art.py and
  copied to the same place in the site), and elsewhere the social card of the front
  page (images/modernmath/art/social-card.jpg, its `thumbnail`); with its size and
  description;
* twitter:card (summary_large_image), og:type, og:site_name, og:url, og:description
  (the page's `description` if it has one, otherwise the subtitle of ModernMath), and
  <meta name="description"> where the page has a description;
* <link rel="canonical">, and <link rel="apple-touch-icon"> to /apple-touch-icon.png,
  copied here from images/modernmath/apple-touch-icon.png;
* a small script that opens links to other pages of modernmath.com in the same tab.
  mystmd opens every full address in a new tab, and so the top menu, the cards of the
  front page and the links to the search, the graphs, the atlas and the LaTeX version
  (which are not MyST pages) each opened a new tab. Links to other sites still open in
  a new tab, downloads are left alone, and a click with a modifier key or the middle
  button keeps its usual meaning.

Usage (from myst/, as in .github/workflows/build.yml):
    python3 tools/head_tags.py SITE
"""

import html
import re
import shutil
import sys
from pathlib import Path

import yaml

MYST = Path(__file__).resolve().parents[1]
REPO = MYST.parent
sys.path.insert(0, str(REPO / "latex" / "tools"))
import layout  # noqa: E402  (latex/tools/layout.py)

AREAS = {folder[3:]: (folder[:2], title) for folder, title, _ in layout.PARTS}
ORIGIN = "https://modernmath.com"
SUBTITLE = "A living, hypertextual encyclopaedia of modern mathematics."
CARD_ALT = ("The emblem of ModernMath, a navy serif M entwined with a green leafy stem, "
            "beside its name and subtitle.")
MARK = "<!-- head_tags.py -->"

# Opens same-site links that mystmd marked target="_blank" in the same tab.
SAME_TAB = (
    '<script>document.addEventListener("click",function(e){'
    'var a=e.target&&e.target.closest&&e.target.closest("a[target=_blank]");'
    'if(!a||a.origin!==location.origin||a.hasAttribute("download")||e.defaultPrevented'
    '||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;'
    'e.preventDefault();location.assign(a.href)},true)</script>'
)


def page_of(source):
    """The built page of a MyST file: numbers dropped, as with `folders: true`."""
    parts = [re.sub(r"^\d+-", "", p) for p in source.with_suffix("").parts]
    if parts and parts[-1] == "index":
        parts = parts[:-1]
    return Path(*parts, "index.html")


def descriptions():
    """The `description` of each MyST file that has one, by its built page."""
    found = {}
    for source in MYST.rglob("*.md"):
        relative = source.relative_to(MYST)
        if relative.parts[0] in ("_build", "tools", "widgets"):
            continue
        text = source.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            continue
        end = text.find("\n---", 4)
        if end < 0:
            continue
        front = yaml.safe_load(text[4:end]) or {}
        if isinstance(front, dict) and isinstance(front.get("description"), str):
            found[page_of(relative)] = " ".join(front["description"].split())
    return found


def meta(attribute, name, content):
    return f'<meta {attribute}="{name}" content="{html.escape(content, quote=True)}"/>'


def absolute(url):
    return ORIGIN + url if url.startswith("/") else url


def main():
    site = Path(sys.argv[1]).resolve()
    front = (site / "index.html").read_text(encoding="utf-8")
    card = re.search(r'<meta property="og:image" content="([^"]+)"', front)
    card = absolute(card.group(1)) if card and "social-card" in card.group(1) else None
    if not card:
        sys.exit("The front page has no social card as its og:image (see myst/index.md).")
    shutil.copy(REPO / "images" / "modernmath" / "apple-touch-icon.png",
                site / "apple-touch-icon.png")
    described = descriptions()
    area_cards = {}
    for slug in AREAS:
        source = REPO / "images" / "modernmath" / "art" / "areas" / f"{slug}-card.jpg"
        if source.is_file():
            target = site / "images" / "modernmath" / "art" / "areas"
            target.mkdir(parents=True, exist_ok=True)
            shutil.copy(source, target / source.name)
            area_cards[slug] = f"{ORIGIN}/images/modernmath/art/areas/{source.name}"
    done = 0
    for page in sorted(site.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        head_end = text.find("</head>")
        if head_end < 0 or MARK in text or 'content="mystmd"' not in text[:head_end]:
            continue
        head, rest = text[:head_end], text[head_end:]
        relative = page.relative_to(site)
        if relative.name == "index.html":
            parent = relative.parent.as_posix()
            url = f"{ORIGIN}/" if parent == "." else f"{ORIGIN}/{parent}/"
        else:
            url = f"{ORIGIN}/{relative.as_posix()}"
        # Full addresses for the picture mystmd chose; the social card where it chose none.
        head = re.sub(r'(<meta (?:property="og:image"|name="image") content=")(/[^"]*)"',
                      lambda m: f'{m.group(1)}{ORIGIN}{m.group(2)}"', head)
        image = re.search(r'<meta property="og:image" content="([^"]+)"', head)
        tags = [MARK]
        area = relative.parts[0] if len(relative.parts) > 1 else None
        own = area_cards.get(area, card)
        if not image:
            tags += [meta("property", "og:image", own), meta("name", "image", own)]
            image_url = own
        elif image.group(1) == card and own != card:
            head = head.replace(f'content="{card}"', f'content="{own}"')
            image_url = own
        else:
            image_url = image.group(1)
        if image_url == own:
            alt = CARD_ALT
            if own != card:
                code, title = AREAS[area]
                alt = (f"{title}, the area {code}-XX of MSC2020 in ModernMath, beside the "
                       "emblem of ModernMath.")
            tags += [meta("property", "og:image:width", "1200"),
                     meta("property", "og:image:height", "630"),
                     meta("property", "og:image:alt", alt)]
        description = described.get(relative)
        if description:
            tags.append(meta("name", "description", description))
        tags += [meta("property", "og:description", description or SUBTITLE),
                 meta("property", "og:type", "website"),
                 meta("property", "og:site_name", "ModernMath"),
                 meta("property", "og:url", url),
                 meta("name", "twitter:card", "summary_large_image"),
                 f'<link rel="canonical" href="{url}"/>',
                 '<link rel="apple-touch-icon" href="/apple-touch-icon.png"/>',
                 SAME_TAB]
        page.write_text(head + "".join(tags) + rest, encoding="utf-8")
        done += 1
    print(f"Completed the head of {done} MyST pages "
          f"({len(described)} with a description of their own, {len(area_cards)} area cards)")


if __name__ == "__main__":
    main()
