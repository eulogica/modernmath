"""Tests of the pages of the classes of MSC2020 (page() in msc/tools/pages.py), which all have one
layout: the areas, their sub-areas, their subjects, and the hyphen classes, with the highlights
of the pages (msc/tools/highlights.py), and of the list of the areas on the home pages.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "msc" / "tools"))
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import layout  # noqa: E402
import pages  # noqa: E402
import highlights  # noqa: E402  (it imports pages, through myst/tools/head_tags.py)


def soup_of(html):
    return BeautifulSoup(html, "html.parser")


class AreaPagesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        cls.guides = cls.tree.guides

        def written(codes):
            return {c: soup_of(pages.page(cls.tree, c)) for c in codes}
        cls.pages = written(cls.tree.children[pages.msc.ROOT])
        cls.subs = written(sub for code in cls.pages for sub in cls.tree.children[code])
        # The subjects that hold pages or are a secondary code of some, and a sample of the others.
        subjects = [c for sub in cls.subs for c in cls.tree.children[sub]]
        used = [c for c in subjects if cls.tree.entries_under(c) or cls.tree.secondary_of(c)]
        cls.subjects = written(dict.fromkeys(used + subjects[::25]))
        cls.forms = written(sorted(cls.tree.forms)[::25])
        cls.all = cls.pages | cls.subs | cls.subjects

    def test_every_class_has_the_same_layout(self):
        order = ["crumbs", "kind", "guide", "kids", "related", "xref"]
        for code, page in (self.all | self.forms).items():
            self.assertEqual(page.body["class"], ["area"], code)
            parts = [c for tag in page.main.find_all(True, recursive=False) for c in tag.get("class", []) if c in order]
            self.assertEqual(parts, [c for c in order if c in parts], code)
            self.assertLessEqual({"crumbs", "kind", "xref"}, set(parts), code)
            self.assertEqual("guide" in parts, code in self.guides, code)
            self.assertEqual("kids" in parts, code not in self.forms, code)
            self.assertEqual(len(page.find_all("h1")), 1)

    def test_every_area_and_every_sub_area_has_a_guide(self):
        self.assertLessEqual(self.pages.keys() | self.subs.keys(), self.guides.keys())

    def test_a_page_links_to_what_it_holds_and_to_its_cross_references(self):
        for code, page in self.all.items():
            found = {a["href"] for a in page.main.find_all("a", href=True)}
            kids = self.tree.children.get(code, [])
            expected = {self.tree.entries[c]["url"] if c in self.tree.entries else pages.url(c) for c in kids}
            expected |= {pages.url(e["target"]) for e in self.tree.msc_out(code)}
            expected |= {pages.url(e["source"]) for e in self.tree.msc_in(code)}
            self.assertEqual(expected - found, set(), code)

    def test_an_area_goes_from_what_it_is_to_its_sub_areas(self):
        for code, page in self.pages.items():
            headings = [h.get_text() for h in page.find_all("h2")]
            self.assertEqual(headings[0], "Sub-areas", code)
            self.assertNotIn("Start here", headings)

    def test_the_area_dropdowns_list_every_subject_once_and_no_content_pages(self):
        for code, page in self.pages.items():
            subs = page.select("details.sub")
            self.assertEqual(len(subs), len(self.tree.children[code]))
            for sub, box in zip(self.tree.children[code], subs):
                subjects = self.tree.children[sub]
                held = [c for c in subjects if self.tree.entries_under(c)]
                empty = [c for c in subjects if not self.tree.entries_under(c)]
                self.assertEqual([a["href"] for a in box.select(".held > li > a")],
                                 [pages.url(c) for c in held])
                self.assertEqual([a["href"] for a in box.select(".empty a")],
                                 [pages.url(c) for c in empty])
                # The dropdown links to the subjects only: the name above it is the link to the sub-area.
                self.assertEqual([a["href"] for a in box.select(".body a")],
                                 [*map(pages.url, held), *map(pages.url, empty)])
                self.assertEqual("none-yet" in box["class"], not held)

    def test_the_name_of_each_sub_area_is_the_link_to_its_page_which_leads_back(self):
        for code, page in self.pages.items():
            soup = page
            self.assertEqual([a["href"] for a in soup.select("details.sub > summary a")],
                             list(map(pages.url, self.tree.children[code])))
            self.assertEqual([a["href"] for a in soup.select("details.sub > summary > h3 > a")],
                             list(map(pages.url, self.tree.children[code])))
            # The arrow is outside the link, so that it unfolds the sub-area.
            self.assertEqual(len(soup.select("details.sub > summary > svg")), len(self.tree.children[code]))
        for sub, page in self.subs.items():
            crumbs = page.select(".crumbs a")
            self.assertEqual([a["href"] for a in crumbs], ["/", pages.url(self.tree.node[sub]["parent"])])
        for code, page in self.subjects.items():
            crumbs = page.select(".crumbs a")
            self.assertEqual([a["href"] for a in crumbs], ["/", *map(pages.url, self.tree.path(code)[1:-1])])

    def test_a_sub_area_has_its_subjects_which_unfold_to_their_pages(self):
        for sub, soup in self.subs.items():
            self.assertEqual(soup.select_one(".kids h2").get_text(), "Subjects")
            held = [c for c in self.tree.children[sub] if self.tree.children.get(c)]
            boxes = soup.select("details.sub")
            self.assertEqual([a["href"] for a in soup.select("details.sub > summary > h3 > a")],
                             list(map(pages.url, held)))
            self.assertEqual([[a["href"] for a in box.select(".body a")] for box in boxes],
                             [[self.tree.entries[s]["url"] for s in self.tree.children[c]] for c in held])
            self.assertEqual([a["href"] for a in soup.select(".empty a")],
                             [pages.url(c) for c in self.tree.children[sub] if c not in held])

    def test_a_subject_has_each_of_its_pages_with_a_link_and_a_highlight(self):
        for code, soup in self.subjects.items():
            stems = self.tree.children.get(code, [])
            boxes = soup.select("details.sub")
            self.assertEqual([box.select_one("summary a")["href"] for box in boxes],
                             [self.tree.entries[s]["url"] for s in stems], code)
            for stem, box in zip(stems, boxes):
                self.assertGreater(len(box.select_one(".body p").get_text()), 80,
                                   f"the opening of {stem} says too little by itself: begin it with the subject of the page, "
                                   'or give its MyST file a description (AGENTS.md, "The pages of areas, sub-areas and subjects")')
            self.assertEqual("no pages under this subject" in soup.main.get_text(), not stems)

    def test_the_statements_of_a_highlight_are_on_its_page(self):
        for code in self.subjects:
            for stem in self.tree.children.get(code, []):
                source = (ROOT / layout.myst_rel(stem)).read_text(encoding="utf-8")
                labels = {layout.myst_id(label) for label in re.findall(r"^:label: (\S+)$", source, re.M)}
                opening, _, statements = highlights.highlight(stem)
                self.assertLessEqual({anchor for _, anchor in statements}, labels, stem)
                for title, _ in statements:
                    self.assertNotRegex(re.sub(r"\\\(.*?\\\)", "x", title), r"--|``|''|[\\{}$\ue000]", stem)
                self.assertNotRegex(opening, r"\{\w+:?\w*\}`|\]\(|\$", stem)

    def test_an_opening_stops_before_what_the_page_contains(self):
        def of(text):
            return highlights.opening(f"(sec-x)=\n# A title\n\n{text}\n\nMore.\n")
        long = "A set $A<B$ is *small* if it is not large, which holds for all the sets that are studied on any of the pages of this area, and on others."
        shown = long.replace("$A<B$", r"\(A&lt;B\)").replace("*small*", "<em>small</em>")
        self.assertEqual(of(long.replace("small", "small $A^*$") + " Every $A^*$ is a C*-algebra, a W\\*-algebra."),
                         shown.replace("small", r"small \(A^*\)") + r" Every \(A^*\) is a C*-algebra, a W*-algebra.")
        self.assertEqual(of("The norm is\n$$\n\\|a\\|=1.\n$$\nIn particular, $a\\ne0$."),
                         r"The norm is \[\|a\|=1.\] In particular, \(a\ne0\).")
        self.assertEqual(of(long + " This page defines it."), shown)
        self.assertEqual(of(long + " By {prf:ref}`thm-x`, it is."), shown)
        self.assertEqual(of("Short ([](#sec-y)). This page treats [sets](#sec-z)."), "Short. This page treats sets.")
        self.assertRaises(ValueError, of, "Some `code` here.")

    def test_the_related_pages_are_those_elsewhere_with_a_secondary_code_there(self):
        def shown(page):
            return {a["href"] for a in page.select(".related li a")}
        for sub, page in self.subs.items():
            self.assertEqual(shown(page), {e["url"] for e in self.tree.entries.values() if e["primary"][:3] != sub[:3]
                                           and any(c[:3] == sub[:3] for c in e["secondary"])})
        for code, page in self.subjects.items():
            self.assertEqual(shown(page), {self.tree.entries[s]["url"] for s in self.tree.secondary_of(code)})

    def test_the_home_pages_list_the_areas_and_nothing_below_them(self):
        with mock.patch.object(pages, "Tree", lambda: self.tree):
            lines, latex = pages.areas_markdown().split("\n"), soup_of(pages.areas_html())
        areas = self.tree.children[pages.msc.ROOT]
        self.assertEqual([re.search(r"/msc/([^/]+)/\)", line).group(1) for line in lines if "- [" in line],
                         [c for c in areas if self.tree.entries_under(c)])
        self.assertEqual([a["href"] for a in latex.find_all("a")], list(map(pages.url, areas)))

    def test_the_introduction_of_an_area_lists_its_sub_areas_in_both_versions(self):
        for slug, _, _ in layout.PARTS:
            codes = self.tree.children[f"{slug[:2]}-XX"]
            self.assertEqual(list(pages.introduced(slug)), codes, slug)
            latex = (ROOT / "latex" / "entries" / slug / "00-about.tex").read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"^\\item \\href\{https://modernmath\.com/msc/(\d\d[A-Z]xx)/\}\{\1 ", latex, re.M),
                             codes, slug)

    def test_the_page_of_an_area_says_of_each_sub_area_what_its_introduction_or_its_guide_says(self):
        for code, page in self.pages.items():
            texts = pages.sub_area_texts(self.tree, code)
            self.assertEqual(list(texts), self.tree.children[code])
            for sub, box in zip(self.tree.children[code], page.select("details.sub")):
                about = box.select_one(".about")
                self.assertEqual(about.get_text() if about else "", soup_of(texts[sub]).get_text(), sub)

    def test_a_text_that_only_repeats_the_title_is_left_out(self):
        self.assertEqual(pages.beyond_title("Shock waves and blast waves in fluid mechanics", "shock waves and blast waves."), "")
        self.assertEqual(pages.beyond_title("Statics", "statics."), "")
        self.assertEqual(pages.beyond_title("Kinematics", "the kinematics of particles and robots."),
                         "the kinematics of particles and robots.")
        self.assertEqual(pages.beyond_title("Tropical geometry", "tropical geometry: foundations and applications."),
                         "foundations and applications.")

    def test_the_text_of_a_sub_area_has_its_formulas_and_no_other_markup(self):
        def read(text):
            pages.introduced.cache_clear()
            with tempfile.TemporaryDirectory() as folder:
                (Path(folder) / "x").mkdir()
                (Path(folder) / "x" / "index.md").write_text(
                    f"* [03Exx Set theory](https://modernmath.com/msc/03Exx/): {text}\n", encoding="utf-8")
                with mock.patch.object(layout, "MYST", Path(folder)):
                    return pages.introduced("x")
        self.addCleanup(pages.introduced.cache_clear)
        self.assertEqual(read("the $\\Delta$-system\n  [lemma](#sec-x)."), {"03Exx": "The \\(\\Delta\\)-system lemma."})
        self.assertEqual(read("C\\*-algebras."), {"03Exx": "C*-algebras."})
        self.assertRaises(ValueError, read, "see {cite:p}`Kechris1995`.")

    def test_a_list_of_cross_references_without_any_is_left_out(self):
        for code, page in self.all.items():
            text = page.select_one(".xref").get_text()
            self.assertEqual("It points to (" in text, bool(self.tree.msc_out(code)))
            self.assertEqual("Classes that point to it (" in text, bool(self.tree.msc_in(code)))

    def test_the_menu_at_the_top_is_that_of_the_myst_pages(self):
        nav = yaml.safe_load((ROOT / "myst" / "myst.yml").read_text(encoding="utf-8"))["site"]["nav"]

        def read(items):
            return [(i["title"], read(i["children"]) if "children" in i else
                     re.sub(r"^https://modernmath\.com", "", i["url"]).rstrip("/")) for i in items]

        def ours(items):
            return [(title, to.rstrip("/") if isinstance(to, str) else ours(to)) for title, to in items]
        self.assertEqual(ours(pages.SITE_NAV), read(nav))

    def test_the_menu_beside_the_page_opens_what_the_menu_of_the_site_opens(self):
        menu = {pages.menu_page(slug) for slug, _, _ in layout.PARTS}
        for code, soup in self.all.items():
            area, part = f"{code[:2]}-XX", pages.part_of_area(code)
            # An area without an introduction is in the menu of its own classes only.
            self.assertEqual([a["href"] for a in soup.select("#side > ul > li > a")],
                             [pages.url(c) for c in sorted(menu | {area})])
            self.assertEqual([a["href"] for a in soup.select("#side > ul > li > ul > li > a")],
                             ["/" + layout.myst_slug(f"{part}/00-about")] * bool(part)
                             + [pages.url(c) for c in self.tree.children[area]])
            beside = self.tree.children[self.tree.node[code]["parent"]] if code in self.subjects else []
            self.assertEqual([a["href"] for a in soup.select("#side ul ul ul a")],
                             [pages.url(c) for c in beside if c == code or self.tree.children.get(c)])
            self.assertEqual([a["href"] for a in soup.select("#side [aria-current]")], [pages.url(code)])

    def test_the_pictures_of_the_page_are_in_the_repository(self):
        for name in ("logo.svg", "logo-dark.svg"):
            self.assertTrue((pages.ART / name).is_file(), name)
        for code, page in self.pages.items():
            shown = [img["src"] for img in page.select("img.banner")]
            self.assertEqual(shown, [f"/msc/img/{pages.banner_name(code, s)}" for s in ("", "-dark")])
            if pages.part_of_area(code):  # pages.py draws that of an area without a folder
                for s in ("", "-dark"):
                    self.assertTrue((pages.ART / "art" / "areas" / pages.banner_name(code, s)).is_file(), code)


if __name__ == "__main__":
    unittest.main()
