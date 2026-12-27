"""Regression tests for the MyST metadata writer and MSC breadcrumbs."""
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "myst" / "tools"))
import head_tags  # noqa: E402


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
            with patch.object(head_tags, "MYST", myst), patch.object(head_tags, "REPO", root), \
                 patch.object(head_tags, "Tree", FixtureTree), patch.object(sys, "argv", ["head_tags.py", str(site)]):
                head_tags.main()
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
                # The introduction of an area has the path to the area.
                result = Head(intro)
                self.assertEqual(result.breadcrumbs[0]["@type"], "BreadcrumbList")
                items = result.breadcrumbs[0]["itemListElement"]
                self.assertEqual([item["item"] for item in items],
                                 [head_tags.ORIGIN + "/", head_tags.ORIGIN + "/associative-rings/"])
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


if __name__ == "__main__":
    unittest.main()
