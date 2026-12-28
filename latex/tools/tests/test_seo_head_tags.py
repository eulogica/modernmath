"""Regression tests for the MyST metadata writer and MSC breadcrumbs."""
import io
import json
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "myst" / "tools"))
import head_tags  # noqa: E402

# The breadcrumb in the scripts of the theme, word for word as in the site that mystmd 1.15.0
# built on 27 December 2026: the function that makes its items (_assets/dist-*.js) and the
# component that draws them (_assets/_-*.js).
THEME = {
    "dist-L0z2u8h2.js":
        "function getBreadcrumbs(e,t,n){var r;if(!n||!e)return[];let c=getProjectHeadings(e,t)??[],"
        "f=c.findIndex(e=>e.slug===n);if(f<=0)return[];let p=e=>e.short_title||e.title,"
        "m=e=>({title:p(e),path:e.path}),E=[],A=c[f].level;for(let e=f-1;e>0;e--){let t=c[e];"
        "t.level<A&&(A=t.level,E.unshift(m(t)))}return E.unshift(m(c[0])),E.push({title:p(c[f])}),E}",
    "_-Dtrusp7j.js":
        "function wi({items:e}){let t=Be();return(0,B.jsx)(`nav`,{\"aria-label\":`Breadcrumb`,"
        "className:`myst-breadcrumbs not-prose min-w-0 mr-2`,children:(0,B.jsx)(`ol`,{className:`flex "
        "flex-wrap items-center gap-1 pl-0 my-0 list-none text-myst-text-secondary`,children:e.map((n,r)=>"
        "{let i=r===0,a=r===e.length-1,o=i?(0,B.jsxs)(B.Fragment,{children:[(0,B.jsx)(yt,{className:`w-4 "
        "h-4`}),(0,B.jsx)(`span`,{className:`sr-only`,children:n.title})]}):(0,B.jsx)(`span`,{className:"
        "`truncate max-w-[12rem]`,children:n.title});return(0,B.jsxs)(`li`,{className:`flex items-center "
        "gap-1`,children:[!i&&(0,B.jsx)(F,{\"aria-hidden\":!0,className:`flex-none w-3 h-3 opacity-60`}),"
        "n.path&&!a?(0,B.jsx)(t,{prefetch:`intent`,to:n.path,className:`myst-breadcrumbs-link flex "
        "items-center gap-1 no-underline text-inherit hover:text-myst-active`,children:o}):(0,B.jsx)(`span`,"
        "{\"aria-current\":a?`page`:void 0,className:(0,V.default)(`flex items-center`,{\"text-myst-text\":a}),"
        "children:o})]},r)})})})}",
}


def write_theme(site, theme=None):
    """The scripts of the theme, without which main() warns that the breadcrumbs have no links."""
    for name, text in (theme or THEME).items():
        script = site / "_assets" / name
        script.parent.mkdir(parents=True, exist_ok=True)
        script.write_text(text, encoding="utf-8")


class Head(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.metas = []
        self.canonicals = []
        self.breadcrumbs = []
        self._json = None
        self.feed(path.read_text(encoding="utf-8").split("</head>", 1)[0])

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta":
            self.metas.append(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs["href"])
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self._json = []

    def handle_data(self, data):
        if self._json is not None:
            self._json.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._json is not None:
            self.breadcrumbs.append(json.loads("".join(self._json)))
            self._json = None

    def meta(self, attribute, name):
        return [m.get("content") for m in self.metas if m.get(attribute) == name]


class FixtureTree:
    stem = "16-associative-rings/14-maschke"
    entries = {stem: {"url": "/associative-rings/maschke/"}}

    def path(self, code):
        if code == "16-XX":
            return ["ModernMath", code]
        return ["ModernMath", "16-XX", "16Sxx", "16S34", code]

    def title(self, code):
        return {self.stem: "Group rings and Maschke's theorem",
                "ModernMath": "ModernMath", "16-XX": "Associative rings",
                "16Sxx": "Rings and algebras", "16S34": "Group rings"}[code]


class SEOHeadTagsTest(unittest.TestCase):
    def test_topic_hubs_get_descriptions_without_overwriting_existing_copy(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            front = root / "index.html"
            front.write_text(
                '<head><meta property="og:image" content="/images/modernmath/art/social-card.jpg"/></head>',
                encoding="utf-8",
            )
            for relative in head_tags.HUB_DESCRIPTIONS:
                page = root / relative
                page.parent.mkdir(parents=True, exist_ok=True)
                existing = '<meta name="description" content="Existing copy"/>' if relative.startswith("latex/") else ""
                page.write_text(f"<head><title>Test</title>{existing}</head>", encoding="utf-8")
            with patch.object(head_tags, "area_cards", return_value={}):
                head_tags.other_pages(root)
            for relative, description in head_tags.HUB_DESCRIPTIONS.items():
                if relative.startswith("latex/"):
                    description = "Existing copy"
                result = Head(root / relative)
                self.assertEqual(result.meta("name", "description"), [description])
                self.assertEqual(result.meta("property", "og:description"), [description])

    def test_existing_mystmd_descriptions_are_replaced_without_duplicates(self):
        description = "Maschke's theorem & group algebras"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            myst = root / "myst"
            source = myst / "16-associative-rings" / "14-maschke.md"
            source.parent.mkdir(parents=True)
            source.write_text(f'---\ndescription: "{description}"\n---\n\n# Maschke\n',
                              encoding="utf-8")
            icon = root / "images/modernmath/apple-touch-icon.png"
            icon.parent.mkdir(parents=True)
            icon.write_bytes(b"fixture")
            site = root / "site"
            article = site / "associative-rings/maschke/index.html"
            article.parent.mkdir(parents=True)
            front = site / "index.html"
            header = ('<html><head><title>Fixture</title>'
                      '<meta name="generator" content="mystmd"/>'
                      '<meta property="og:image" content="/images/modernmath/art/social-card.jpg"/>'
                      '<meta property="og:title" content="Fixture"/>')
            front.write_text(header + '</head><body>Home</body></html>', encoding="utf-8")
            article.write_text(header + '<meta name="description" content="old"/>'
                               '<meta content="older" name="description"/>'
                               '<meta property="og:description" content="old"/>'
                               "<meta content='older' property='og:description'/>"
                               '</head><body>Article</body></html>', encoding="utf-8")
            intro = site / "associative-rings/index.html"
            intro.write_text(header + '</head><body>Introduction</body></html>', encoding="utf-8")
            write_theme(site)
            with patch.object(head_tags, "MYST", myst), patch.object(head_tags, "REPO", root), \
                 patch.object(head_tags, "Tree", FixtureTree), patch.object(sys, "argv", ["head_tags.py", str(site)]):
                # Captured, as every run of main() here: on GitHub a line of a test that begins
                # with ::warning:: is shown as a warning of the build.
                with redirect_stdout(io.StringIO()) as log:
                    head_tags.main()
                self.assertNotIn("breadcrumbs", log.getvalue())
                result = Head(article)
                self.assertEqual(result.meta("property", "og:description"), [description])
                self.assertEqual(result.meta("name", "description"), [description])
                self.assertEqual(result.meta("property", "og:title"), ["Fixture"])
                url = head_tags.ORIGIN + FixtureTree.entries[FixtureTree.stem]["url"]
                self.assertEqual(result.canonicals, [url])
                self.assertEqual(len(result.breadcrumbs), 1)
                breadcrumb = result.breadcrumbs[0]
                self.assertEqual(breadcrumb["@type"], "BreadcrumbList")
                items = breadcrumb["itemListElement"]
                self.assertEqual([item["position"] for item in items], list(range(1, 6)))
                self.assertEqual(items[-1]["item"], url)
                home = Head(front)
                self.assertEqual(home.meta("property", "og:description"), [head_tags.DESCRIPTION])
                self.assertEqual([(d["@type"], d["name"], d["url"]) for d in home.breadcrumbs],
                                 [("WebSite", "ModernMath", head_tags.ORIGIN + "/")])
                # The introduction of an area is under the page of the area, as in the menu.
                result = Head(intro)
                self.assertEqual(result.breadcrumbs[0]["@type"], "BreadcrumbList")
                items = result.breadcrumbs[0]["itemListElement"]
                self.assertEqual([item["item"] for item in items],
                                 [head_tags.ORIGIN + p for p in ("/", "/msc/16-XX/", "/associative-rings/")])
                self.assertEqual([item["position"] for item in items], [1, 2, 3])
                self.assertEqual(items[-1]["name"], "Introduction")
                before = [p.read_bytes() for p in (front, article, intro)]
                with redirect_stdout(io.StringIO()) as log:
                    head_tags.main()
                self.assertEqual([p.read_bytes() for p in (front, article, intro)], before)
                self.assertNotIn("Bibliography", log.getvalue())
                # A page whose list of works keeps the name of the theme is reported.
                works = site / "works/index.html"
                works.parent.mkdir()
                works.write_text(header + '</head><body><section id="references"><header class="'
                                 'myst-bibliography-header">References<a href="#references" title="Link '
                                 'to References">¶</a></header></section></body></html>', encoding="utf-8")
                with redirect_stdout(io.StringIO()) as log:
                    head_tags.main()
                self.assertIn('not called "Bibliography" on 1 MyST pages', log.getvalue())

    def test_the_breadcrumb_has_its_links_in_the_page_and_in_the_theme_or_the_build_warns(self):
        """main() on a page of an area that opens at /msc/, with the theme as it is and changed."""
        addresses = head_tags.menu_addresses()
        path = [next(t for t, to in addresses.items() if to.endswith(f"/msc/{c}/")) for c in ("03-XX", "03Dxx")]
        item = '<li><span class="flex items-center"><span class="truncate max-w-[12rem]">{}</span></span></li>'
        page = ('<html><head><meta name="generator" content="mystmd"/><meta property="og:image" '
                'content="/images/modernmath/art/social-card.jpg"/></head><body><nav aria-label="Breadcrumb" '
                'class="myst-breadcrumbs not-prose min-w-0 mr-2"><ol><li><a class="myst-breadcrumbs-link flex" '
                'href="/">ModernMath</a></li>' + "".join(map(item.format, path)) + '<li><span aria-current="page" '
                'class="flex items-center text-myst-text"><span class="truncate max-w-[12rem]">Partial recursive '
                'functions</span></span></li></ol></nav></body></html>')
        changed = {name: text.replace("to:n.path", "href:n.path") for name, text in THEME.items()}
        self.assertNotEqual(changed, THEME)
        for theme, links in ((THEME, True), (changed, False)):
            with self.subTest(links=links), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                site, article = root / "site", root / "site/mathematical-logic/partial-recursive-functions/index.html"
                icon = root / "images/modernmath/apple-touch-icon.png"
                for file in (icon, article):
                    file.parent.mkdir(parents=True)
                icon.write_bytes(b"fixture")
                article.write_text(page, encoding="utf-8")
                (site / "index.html").write_text(page, encoding="utf-8")
                write_theme(site, theme)
                with patch.object(head_tags, "MYST", root / "myst"), patch.object(head_tags, "REPO", root), \
                     patch.object(head_tags, "Tree", FixtureTree), \
                     patch.object(sys, "argv", ["head_tags.py", str(site)]), \
                     patch.dict(os.environ, {"GITHUB_ACTIONS": "true"}), redirect_stdout(io.StringIO()) as log:
                    head_tags.main()
                nav = head_tags.CRUMBS.search(article.read_text(encoding="utf-8")).group()
                self.assertEqual(re.findall(r'href="([^"]*)"', nav),
                                 ["/", *map(addresses.get, path)] if links else ["/"])
                scripts = {s.name: s.read_text(encoding="utf-8") for s in (site / "_assets").iterdir()}
                self.assertEqual("::warning::The breadcrumbs do not link" in log.getvalue(), not links)
                if links:
                    self.assertIn("path:e.path??e.url,reload:!e.path&&!!e.url}", scripts["dist-L0z2u8h2.js"])
                    self.assertIn("reloadDocument:n.reload,to:n.path,", scripts["_-Dtrusp7j.js"])
                else:  # neither the page nor a script is changed alone
                    self.assertEqual(scripts, changed)


if __name__ == "__main__":
    unittest.main()
