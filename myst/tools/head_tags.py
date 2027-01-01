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
  (the page's `description` if it has one, otherwise that of ModernMath in
  latex/tools/layout.py), and
  <meta name="description"> where the page has a description. An entry without a
  `description` in its front matter gets the first sentence of its opening (opening_of);
* on the front page, its title in the browser tab, with a script that keeps it: the theme
  has no title for that page alone and puts back the name of the site;
* <link rel="canonical">, and <link rel="apple-touch-icon"> to /apple-touch-icon.png,
  copied here from images/modernmath/apple-touch-icon.png;
* for an entry, the introduction of an area and the guide, the date when its text last
  changed (article:modified_time, from latex/tools/dates.py) and a link to its Markdown
  copy (rel="alternate"), which latex/tools/copies.py writes later;
* BreadcrumbList structured data for entries and the introductions of the areas, using their
  displayed MSC2020 path;
* WebSite structured data on the front page (site_json), from which search engines take the
  name of the site;
* a small script that opens links to other pages of modernmath.com in the same tab.
  mystmd opens every full address in a new tab, and so the top menu, the cards of the
  front page and the links to the search, the graphs, the atlas and the LaTeX version
  (which are not MyST pages) each opened a new tab. Links to other sites still open in
  a new tab, downloads are left alone, and a click with a modifier key or the middle
  button keeps its usual meaning;
* citations that lead to the references of the page (cites_inside). mystmd links them to
  the publisher, but only the references of a page link to the literature (AGENTS.md). A
  citation of a work below the "Show all" button of a long list opens the list (CITES);
* the name of that list, "Bibliography" (AGENTS.md), which the theme calls "References", the
  name of the dropdown that holds it (rename_bibliography);
* the links of the breadcrumb over the title to the pages of an area and of its sub-areas in
  the tree of ModernMath, where the menu opens those (link_breadcrumbs).

With --rest, run once the whole site is built (after the search is written), it gives
every other page (the LaTeX version and its tag pages, the search, the dependency
graphs, the atlas, the proof trees and the pages of the tree at /msc/) the same tags
for link previews: og:title (its browser-tab title), og:description (the "How to cite"
line of a tag page, the page's own description, or that of ModernMath; in Unicode, never
TeX), og:image (the card of the page's area where it has one: from the source file of
a LaTeX page or tag page, the code of a class at /msc/, or the graph's area; otherwise
the social card), og:url, a canonical link where the page has none, and the
home-screen icon. Pages that forward to another address, pages that already have
Open Graph tags and the "Page not found" page are left alone.

Every MyST page also loads the search of ModernMath, /search/search.js, which the search
button of the theme and Ctrl K open.

Usage (from myst/, as in .github/workflows/build.yml):
    python3 tools/head_tags.py SITE
    python3 tools/head_tags.py --rest SITE      (from the repository's root folder)
"""

import html
import json
import os
import re
import shutil
import sys
from pathlib import Path

import yaml

MYST = Path(__file__).resolve().parents[1]
REPO = MYST.parent
sys.path.insert(0, str(REPO / "latex" / "tools"))
sys.path.insert(0, str(REPO / "msc" / "tools"))
import dates  # noqa: E402  (latex/tools/dates.py)
import layout  # noqa: E402  (latex/tools/layout.py)
import pages as msc_pages  # noqa: E402  (msc/tools/pages.py)
from pages import Tree, breadcrumb_json  # noqa: E402
from site_map import SYMBOLS, WRAPPERS, untex  # noqa: E402  (latex/tools/site_map.py)

AREAS = {folder[3:]: (folder[:2], title) for folder, title, _ in layout.PARTS}
ORIGIN = "https://modernmath.com"
HOME_TITLE = "ModernMath · Mathematics Encyclopaedia"
DESCRIPTION = layout.DESCRIPTION + "."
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

# Leads the citations of a page to its references where cites_inside cannot: on a page that
# the theme writes later, on a link followed inside the site, and for a work that stands
# below the "Show all" button of a long list, which is then opened.
CITES = (
    '<script>["pointerover","focusin","click"].forEach(function(n){document.addEventListener(n,function(e){'
    'var a=e.target&&e.target.closest&&e.target.closest("cite a[href]"),h,w,b;if(!a)return;'
    'h=a.getAttribute("href");w=a.dataset.work?new URL(a.dataset.work).href:a.href;'
    'function lead(){if(/^#cite-/.test(h))return document.getElementById(h.slice(1));'
    'var l=document.querySelectorAll("#references li[id^=cite-] a[href]"),i;'
    'for(i=0;i<l.length;i++)if(l[i].href===w){a.href=h="#"+l[i].closest("li").id;'
    'a.removeAttribute("target");a.removeAttribute("data-work");return true}}'
    'if(lead())return;'
    'b=document.querySelector("#references li .myst-bibliography-toggle");'
    'if(!b||!/^show all/i.test(b.textContent))return;'
    'b.click();'
    'if(n!=="click"||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey){setTimeout(lead);return}'
    'e.preventDefault();setTimeout(function(){location.hash=lead()?h:"#references"})},true)})</script>'
)
WORK = re.compile(r'<li class="myst-bibliography-item[^>]*\bid="(cite-[^"]+)">(.*?)</li>', re.S)
CITED = re.compile(r'(<cite\b[^>]*>)<a href="(https?://[^"]+)"[^>]*>')


def cites_inside(body):
    """The body of a page, with each citation linked to its work in the references.

    mystmd writes only the first works of a long list into the page. A citation of another
    one leads to the list, and data-work keeps its address, by which CITES finds the work."""
    if 'id="references"' not in body:
        return body
    place = {}
    for key, work in WORK.findall(body):
        for address in re.findall(r'\bhref="([^"]+)"', work):
            place.setdefault(address, key)
    return CITED.sub(lambda m: f'{m.group(1)}<a href="#{place[m.group(2)]}" class="hover-link">'
                     if m.group(2) in place else
                     f'{m.group(1)}<a href="#references" data-work="{m.group(2)}" class="hover-link">', body)


# The heading of the list of works, in a page and in the script of the theme.
HEADING = re.compile(r'(<header class="myst-bibliography-header\b[^>]*>)References(<a\b[^>]*>)')
HEADING_SCRIPT = re.compile(r'(\bmyst-bibliography-header\b[^`"\']*(?P<q>[`"\']),children:\[(?P=q))(?:References|Bibliography)'
                            r'((?P=q),.{0,120}?\btitle:(?P=q)Link to )(?:References|Bibliography)(?=(?P=q))', re.S)


def rename_bibliography(site):
    """Call the list of works "Bibliography" in the scripts of the theme; whether they had it.

    The theme writes the heading twice: in the page, and again in the browser, from its script.
    React draws a page anew when the two differ, so main() renames the heading in the pages only
    when it is renamed here. The anchor #references stays, since links lead to it."""
    renamed = {}
    for script in sorted((site / "_assets").glob("*.js")):
        text = script.read_text(encoding="utf-8")
        if "myst-bibliography-header" in text:
            renamed[script], count = HEADING_SCRIPT.subn(r"\g<1>Bibliography\g<3>Bibliography", text)
            if not count:
                return False
    for script, text in renamed.items():
        script.write_text(text, encoding="utf-8", newline="\n")
    return bool(renamed)


def bibliography_heading(body):
    """The body of a page, with its list of works under the heading "Bibliography"."""
    return HEADING.sub(lambda m: f'{m.group(1)}Bibliography'
                       f'{m.group(2).replace("Link to References", "Link to Bibliography")}', body)


# The breadcrumb over the title of a page, in the scripts of the theme: the function that
# makes its items, and the link of an item.
CRUMB_DATA = re.compile(r'(function getBreadcrumbs\(.{0,900}?\(\{title:[\w$]+\((?P<e>[\w$]+)\),path:(?P=e)\.path)(?=\}\))', re.S)
CRUMB_LINK = re.compile(r'(\bprefetch:(?P<q>[`"\'])intent(?P=q),)(?=to:(?P<n>[\w$]+)\.path,className:(?P=q)myst-breadcrumbs-link\b)')
CRUMB_LINKED = re.compile(r'\(\{title:[\w$]+\((?P<e>[\w$]+)\),path:(?P=e)\.path\?\?(?P=e)\.url,')
CRUMBS = re.compile(r'<nav\b[^>]*\bmyst-breadcrumbs\b[^>]*>.*?</nav>', re.S)
CRUMB = re.compile(r'<span class="flex items-center">(<span class="truncate[^"]*">([^<]*)</span>)</span>')


def link_breadcrumbs(site):
    """Link the items of the breadcrumb that the menu opens at a page in the tree of ModernMath,
    in the scripts of the theme; whether they had the breadcrumb as expected here.

    An area and its sub-areas open their pages at /msc/ (menu_page() in msc/tools/pages.py),
    which are not MyST pages, and the theme links the items of the breadcrumb to MyST pages
    only. It writes the breadcrumb twice, as it does the heading in rename_bibliography.
    reloadDocument has the browser open the page: the theme would look for a MyST page."""
    texts = {s: s.read_text(encoding="utf-8") for s in sorted((site / "_assets").glob("*.js"))}
    if any(map(CRUMB_LINKED.search, texts.values())):
        return True
    changed, data, links = {}, 0, 0
    for script, text in texts.items():
        text, a = CRUMB_DATA.subn(r"\1??\g<e>.url,reload:!\g<e>.path&&!!\g<e>.url", text)
        text, b = CRUMB_LINK.subn(r"\1reloadDocument:\g<n>.reload,", text)
        data, links = data + a, links + b
        if a or b:
            changed[script] = text
    if (data, links) != (1, 1):
        return False
    for script, text in changed.items():
        script.write_text(text, encoding="utf-8", newline="\n")
    return True


def menu_addresses():
    """The areas and the sub-areas that hold pages, which open their pages in the tree of
    ModernMath in the menu: the address of each, by its title there."""
    items = [(title, msc_pages.menu_page(part)) for part, title, _ in layout.PARTS]
    items += [(title, msc_pages.menu_page(layout.part_of(stem), title.split()[0])) for stem, title in layout.strands()]
    return {title: f"{ORIGIN}{msc_pages.url(code)}" for title, code in items}


def breadcrumb_links(body, addresses):
    """The body of a page, with the items of its breadcrumb linked as link_breadcrumbs has the
    theme link them in the browser."""
    def crumbs(nav):
        look = re.search(r'<a\b[^>]*\bclass="(myst-breadcrumbs-link\b[^"]*)"', nav.group())
        if not look:
            return nav.group()
        return CRUMB.sub(lambda m: f'<a class="{look.group(1)}" href="{addresses[html.unescape(m.group(2))]}">{m.group(1)}</a>'
                         if html.unescape(m.group(2)) in addresses else m.group(), nav.group())
    return CRUMBS.sub(crumbs, body, count=1)


# Keeps HOME_TITLE on the front page when the theme, once loaded, sets the title again.
KEEP_TITLE = (
    '<script>(function(){var t=' + json.dumps(HOME_TITLE, ensure_ascii=False) + ';'
    'function keep(){if(location.pathname==="/"&&document.title!==t)document.title=t}'
    'new MutationObserver(keep).observe(document.head,'
    '{childList:true,subtree:true,characterData:true})})()</script>'
)

def site_json():
    """The site as a whole, for the front page: search engines take its name from here."""
    data = {"@context": "https://schema.org", "@type": "WebSite", "name": "ModernMath",
            "alternateName": HOME_TITLE, "url": f"{ORIGIN}/", "description": DESCRIPTION,
            "inLanguage": "en", "license": layout.LICENCE_URL,
            "publisher": {"@type": "Organization", "name": "LogicArtificialis",
                          "url": "https://logicartificialis.org"}}
    markup = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return f'<script type="application/ld+json">{markup}</script>'


# The search of ModernMath (latex/tools/search.js), behind Ctrl K and the search button.
SEARCH = '<script id="mm-search-script" src="/search/search.js" defer></script>'

LONGEST = 300   # characters of a description taken from an opening
ENOUGH = 120    # a first sentence shorter than this is followed by the next, if it fits
REFERENCE = r"(?:\{[\w:]+\}`[^`]*`|\[[^\]]*\]\(#[^)]*\))"
# A parenthesis with a reference, such as ({prf:ref}`thm-x`) or (see [](#sec-y)): dropped.
ASIDE = re.compile(r"\s*\((?:[^()]|\([^()]*\))*?" + REFERENCE + r"(?:[^()]|\([^()]*\))*\)")
COMMANDS = set(SYMBOLS) | set(WRAPPERS.split("|")) | {"mathbb", "mathcal"}


def sentence_of(text):
    """A sentence of a MyST page as plain text, with its maths in Unicode; None if it
    refers to a statement or has maths that Unicode does not write."""
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", ASIDE.sub("", text))
    if re.search(REFERENCE, text) or set(re.findall(r"\\([A-Za-z]+)", text)) - COMMANDS:
        return None
    text = untex(text)
    text = re.sub(r"(?<![\w*])(\*\*?)(?=\S)([^*]+?)(?<=\S)\1(?![\w*])", r"\2", text)
    text = re.sub(r"\\([^\w\s])", r"\1", text)
    return None if TEX.search(text) or "`" in text else text


def opening_sentences(text):
    """The sentences of the first paragraph of an entry, as its MyST source has them."""
    lines = re.split(r"^# .*$", text, maxsplit=1, flags=re.M)[-1].strip()
    first = next((p for p in re.split(r"\n\s*\n", lines)
                  if p.strip() and not re.match(r"[(%:`|#!+-]|\*By ", p.strip())), "")
    # The full stop of a sentence that ends with a displayed formula is inside the formula.
    return re.split(r"(?<=[.?!])(?<!\b[A-Z]\.)\s+(?=[A-Z]|\$[^$])|(?<=[.?!] \$\$)\s+(?=[A-Z]|\$[^$])",
                    " ".join(first.split()))


def opening_of(text):
    """A description of an entry from the first sentences of its opening, as plain text:
    the first one, and those after it while they are few words. None if the first sentence
    cannot be written as plain text: such an entry needs a `description` of its own."""
    found = ""
    for part in opening_sentences(text):
        sentence = sentence_of(part)
        if sentence is None or found and (len(found) >= ENOUGH
                                          or len(found) + len(sentence) >= LONGEST):
            break
        found = f"{found} {sentence}".strip()
    if len(found) > LONGEST:
        found = re.sub(r"[\s,;:(–—-]+\S*$", "", found[:LONGEST - 1]) + "…"
    return found or None


def page_of(source):
    """The built page of a MyST file: numbers dropped, as with `folders: true`."""
    parts = [re.sub(r"^\d+-", "", p) for p in source.with_suffix("").parts]
    if parts and parts[-1] == "index":
        parts = parts[:-1]
    return Path(*parts, "index.html")


def copied():
    """The MyST pages with a Markdown copy, by their built page: the address of the copy
    and the date when the text last changed, if it is known."""
    changed = dates.modified()
    sources = {layout.myst_rel(stem): layout.markdown_rel(stem) for stem in layout.stems()
               if stem != layout.FRONT}
    sources["myst/guide.md"] = "guide.md"
    return {page_of(Path(source).relative_to("myst")): (f"{ORIGIN}/{copy}", changed.get(source))
            for source, copy in sources.items()}


def descriptions():
    """The `description` of each MyST file that has one, by its built page; for an entry
    that has none, one made from its opening."""
    found = {}
    entries = {Path(layout.myst_rel(stem)).relative_to("myst") for stem in layout.stems()
               if not layout.is_intro(stem) and stem != layout.FRONT}
    for source in MYST.rglob("*.md"):
        relative = source.relative_to(MYST)
        if relative.parts[0] in ("_build", "tools", "widgets"):
            continue
        text = source.read_text(encoding="utf-8")
        end = text.find("\n---", 4) if text.startswith("---\n") else -1
        front = yaml.safe_load(text[4:end]) or {} if end >= 0 else {}
        if isinstance(front, dict) and isinstance(front.get("description"), str):
            found[page_of(relative)] = " ".join(front["description"].split())
        elif relative in entries:
            opening = opening_of(text)
            if opening:
                found[page_of(relative)] = opening
            else:
                print(f"{source}: no description, and none can be made from its opening")
    return found


def meta(attribute, name, content):
    return f'<meta {attribute}="{name}" content="{html.escape(content, quote=True)}"/>'


def strip_meta(head, attribute, name):
    """Remove existing instances of a generated meta tag, including mystmd's."""
    pattern = (rf'<meta\b(?=[^>]*\s{attribute}\s*=\s*["\']'
               rf'{re.escape(name)}["\'])[^>]*>')
    return re.sub(pattern, "", head, flags=re.I)


def absolute(url):
    return ORIGIN + url if url.startswith("/") else url


def page_url(site, page):
    """The address of a built page: a folder for index.html, the file otherwise."""
    relative = page.relative_to(site)
    if relative.name == "index.html":
        parent = relative.parent.as_posix()
        return f"{ORIGIN}/" if parent == "." else f"{ORIGIN}/{parent}/"
    return f"{ORIGIN}/{relative.as_posix()}"


def area_cards(site):
    """Copy the cards of the areas into the site; their addresses, by area."""
    cards = {}
    for slug in AREAS:
        source = REPO / "images" / "modernmath" / "art" / "areas" / f"{slug}-card.jpg"
        if source.is_file():
            target = site / "images" / "modernmath" / "art" / "areas"
            target.mkdir(parents=True, exist_ok=True)
            shutil.copy(source, target / source.name)
            cards[slug] = f"{ORIGIN}/images/modernmath/art/areas/{source.name}"
    return cards


def card_alt(area):
    code, title = AREAS[area]
    return f"{title}, the area {code}-XX of MSC2020 in ModernMath, beside the emblem of ModernMath."


# As in latex/tools/check_site.py: what counts as TeX in a description.
TEX = re.compile(r"\\[A-Za-z]{2,}|\\[()\[\]]|\$(?!\s)[^$]+?(?<!\s)\$|[_^]\{")
SOURCE = re.compile(r'class="source-links"(?:(?!</p>).)*?latex/entries/\d\d-([a-z-]+)/', re.S)
CITE = re.compile(r'<p class="cite-as">(.*?)</p>', re.S)


def area_of(relative, text):
    """The area of a page that is not a MyST page, if it belongs to one."""
    parts = relative.parts
    if parts[0] == "msc" and len(parts) > 2:
        return next((s for s, (code, _) in AREAS.items() if parts[1][:2] == code), None)
    if parts[0] == "depgraph" and len(parts) > 2 and parts[1] in AREAS:
        return parts[1]
    if parts[0] == "latex":
        m = SOURCE.search(text)
        if m and m.group(1) in AREAS:
            return m.group(1)
    return None


def description_of(head, text):
    """A tag page's "How to cite" line, else the page's own description, else that
    of ModernMath; in Unicode, and that of ModernMath if TeX would be left in it."""
    m = CITE.search(text)
    if m:
        found = untex(html.unescape(re.sub(r"<[^>]+>", "", m.group(1))))
    else:
        m = re.search(r'<meta name="description" content="([^"]*)"', head)
        found = html.unescape(m.group(1)) if m else ""
    found = " ".join(found.split())
    return found if found and not TEX.search(found) else DESCRIPTION


HUB_DESCRIPTIONS = {
    "depgraph/index.html": "Browse ModernMath dependency graphs by subject and see how pages connect across the encyclopaedia.",
    "latex/index.html": "Read the LaTeX edition of ModernMath, with definitions, theorems, proofs, and permanent tags for citation.",
    "msc/index.html": "Browse ModernMath by Mathematics Subject Classification (MSC2020), from broad areas to individual topics and pages.",
    "proof-tree/main/index.html": "The main results of ModernMath in order, each with its proof tree: the definitions, theorems, and cited results that it depends on.",
    "proof-tree/index.html": "Explore the ModernMath proof tree and trace the definitions, theorems, and cited results each statement depends on.",
}


def other_pages(site):
    """Link previews for every page of the site that mystmd did not build."""
    front = (site / "index.html").read_text(encoding="utf-8")
    card = re.search(r'<meta property="og:image" content="([^"]+)"', front)
    if not card or "social-card" not in card.group(1):
        sys.exit("Run head_tags.py on the MyST pages first: the front page has no social card.")
    card = absolute(card.group(1))
    cards = area_cards(site)
    done = 0
    for page in sorted(site.rglob("*.html")):
        if page.name == "404.html":
            continue
        text = page.read_text(encoding="utf-8")
        head_end = text.find("</head>")
        if head_end < 0 or MARK in text[:head_end]:
            continue
        head, tail = text[:head_end], text[head_end:]
        if ('content="mystmd"' in head or 'property="og:' in head
                or re.search(r'http-equiv="?refresh', head, re.I)):
            continue
        relative = page.relative_to(site)
        url = page_url(site, page)
        area = area_of(relative, text)
        image, alt = (cards[area], card_alt(area)) if area in cards else (card, CARD_ALT)
        tags = [MARK]
        title = re.search(r"<title>(.*?)</title>", head, re.S)
        if title:
            tags.append(meta("property", "og:title", " ".join(html.unescape(title.group(1)).split())))
        description = description_of(head, text)
        hub_description = HUB_DESCRIPTIONS.get(relative.as_posix())
        if hub_description and strip_meta(head, "name", "description") == head:
            description = hub_description
            tags.append(meta("name", "description", description))
        tags += [meta("property", "og:description", description),
                 meta("property", "og:image", image),
                 meta("property", "og:image:width", "1200"),
                 meta("property", "og:image:height", "630"),
                 meta("property", "og:image:alt", alt),
                 meta("property", "og:type", "website"),
                 meta("property", "og:site_name", "ModernMath"),
                 meta("property", "og:url", url),
                 meta("name", "twitter:card", "summary_large_image")]
        if 'rel="canonical"' not in head:
            tags.append(f'<link rel="canonical" href="{url}"/>')
        if "apple-touch-icon" not in head:
            tags.append('<link rel="apple-touch-icon" href="/apple-touch-icon.png"/>')
        page.write_text(head + "".join(tags) + tail, encoding="utf-8", newline="\n")
        done += 1
    print(f"Completed the head of {done} other pages (link previews)")


def main():
    if sys.argv[1:2] == ["--rest"]:
        return other_pages(Path(sys.argv[2]).resolve())
    site = Path(sys.argv[1]).resolve()
    front = (site / "index.html").read_text(encoding="utf-8")
    card = re.search(r'<meta property="og:image" content="([^"]+)"', front)
    card = absolute(card.group(1)) if card and "social-card" in card.group(1) else None
    if not card:
        sys.exit("The front page has no social card as its og:image (see myst/index.md).")
    shutil.copy(REPO / "images" / "modernmath" / "apple-touch-icon.png",
                site / "apple-touch-icon.png")
    described = descriptions()
    copies = copied()
    cards = area_cards(site)
    tree = Tree()
    entry_stems = {entry["url"].rstrip("/") + "/": stem for stem, entry in tree.entries.items()}
    renamed = rename_bibliography(site)
    addresses = menu_addresses()
    linked = link_breadcrumbs(site) if addresses else False
    done = old_name = 0
    for page in sorted(site.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        head_end = text.find("</head>")
        if head_end < 0 or MARK in text or 'content="mystmd"' not in text[:head_end]:
            continue
        head, rest = text[:head_end], text[head_end:]
        relative = page.relative_to(site)
        url = page_url(site, page)
        path = url.removeprefix(ORIGIN)
        if relative == Path("index.html"):
            head = re.sub(r"<title>[^<]*</title>",
                          f"<title>{HOME_TITLE}</title>", head, count=1)
        # Full addresses for the picture mystmd chose; the social card where it chose none.
        head = re.sub(r'(<meta (?:property="og:image"|name="image") content=")(/[^"]*)"',
                      lambda m: f'{m.group(1)}{ORIGIN}{m.group(2)}"', head)
        image = re.search(r'<meta property="og:image" content="([^"]+)"', head)
        tags = [MARK]
        area = relative.parts[0] if len(relative.parts) > 1 else None
        own = cards.get(area, card)
        if not image:
            tags += [meta("property", "og:image", own), meta("name", "image", own)]
            image_url = own
        elif image.group(1) == card and own != card:
            head = head.replace(f'content="{card}"', f'content="{own}"')
            image_url = own
        else:
            image_url = image.group(1)
        if image_url == own:
            alt = card_alt(area) if own != card else CARD_ALT
            tags += [meta("property", "og:image:width", "1200"),
                     meta("property", "og:image:height", "630"),
                     meta("property", "og:image:alt", alt)]
        description = described.get(relative)
        if description:
            head = strip_meta(head, "name", "description")
            tags.append(meta("name", "description", description))
        # Newer versions of mystmd already emit og:description from front matter.
        # Keep exactly one, with the same authoritative description as above.
        head = strip_meta(head, "property", "og:description")
        tags += [meta("property", "og:description", description or DESCRIPTION),
                 meta("property", "og:type", "website"),
                 meta("property", "og:site_name", "ModernMath"),
                 meta("property", "og:url", url),
                 meta("name", "twitter:card", "summary_large_image"),
                 f'<link rel="canonical" href="{url}"/>',
                 '<link rel="apple-touch-icon" href="/apple-touch-icon.png"/>',
                 f'<link rel="license" href="{layout.LICENCE_URL}"/>',
                 SAME_TAB, CITES, SEARCH]
        if relative in copies:
            copy, changed = copies[relative]
            tags.append(f'<link rel="alternate" type="text/markdown" href="{copy}"/>')
            if changed:
                tags.append(meta("property", "article:modified_time", changed))
        if relative == Path("index.html"):
            tags += [KEEP_TITLE, site_json()]
        if path in entry_stems:
            tags.append(breadcrumb_json(tree, entry_stems[path], path))
        elif path.strip("/") in AREAS:  # the introduction of an area, under the page of the area
            tags.append(breadcrumb_json(tree, f"{AREAS[path.strip('/')][0]}-XX", path, "Introduction"))
        rest = cites_inside(rest)
        if renamed:
            rest = bibliography_heading(rest)
        if linked:
            rest = breadcrumb_links(rest, addresses)
        old_name += 'id="references"' in rest and ">Bibliography<" not in rest
        page.write_text(head + "".join(tags) + rest, encoding="utf-8", newline="\n")
        done += 1
    if old_name:
        # GitHub shows a line that begins so as a warning of the build.
        print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else ''}The list of works is not "
              f'called "Bibliography" on {old_name} MyST pages: the theme no longer writes its '
              "heading as head_tags.py expects (HEADING, HEADING_SCRIPT)")
    if addresses and not linked:
        print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else ''}The breadcrumbs do not link to "
              "the pages of the areas at /msc/: the theme no longer writes them as head_tags.py "
              "expects (CRUMB_DATA, CRUMB_LINK)")
    print(f"Completed the head of {done} MyST pages "
          f"({len(described)} with a description of their own, {len(cards)} area cards)")


if __name__ == "__main__":
    main()
