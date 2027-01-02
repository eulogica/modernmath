"""Tests of the dependency graph of the areas on /latex/graph.html (area_overview.py): which
arrows it draws, that no area is lost, that each box opens the graph of its area, that the
table under it has every link, drawn or not, and that the page says what the drawing leaves out.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import html
import itertools
import re
import shutil
import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import area_overview  # noqa: E402
import depgraph  # noqa: E402
import layout  # noqa: E402
import site_map  # noqa: E402

LOGIC, SETS, ORDER = (part for part, _, _ in layout.PARTS[:3])


def source(files, deps):
    """The data of site_map.read for statements in these files (label -> file) that use
    others in their text and in their proofs (label -> two lists)."""
    return {"statements": [dict(label=label, file=file) for label, file in files.items()],
            "deps": {label: dict(statement=s, proof=p) for label, (s, p) in deps.items()}}


SMALL = source({"a": f"{LOGIC}/01-x", "b": f"{LOGIC}/02-y", "c": f"{SETS}/01-z", "d": f"{SETS}/01-z"},
               {"b": (["a"], []), "c": (["a"], ["a", "b"]), "d": (["c"], ["a", "eq:none"]),
                "sec:none": (["a"], [])})


def expected_arrows(uses, least):
    """What area_overview.arrows should give, found link by link and not area by area: a link
    under the threshold is drawn when it is the first of the strongest links at one of its ends."""
    def first_of_the_strongest(link, end):
        return all((uses[other], link) <= (uses[link], other) for other in uses if end in other)
    return {link for link in uses
            if uses[link] >= least or any(first_of_the_strongest(link, end) for end in link)}


class UsesTest(unittest.TestCase):
    def test_uses_are_counted_from_the_used_area_to_the_other_once_for_each_statement(self):
        # c uses a (in its text and in its proof: once) and b, and d uses a; b uses a, and d uses
        # c, within their areas; an equation and a section are no statements.
        self.assertEqual(area_overview.uses_across(SMALL), {(LOGIC, SETS): 3})
        self.assertEqual(area_overview.statements_of(SMALL), {LOGIC: 2, SETS: 2})

    def test_links_within_an_area_and_statements_without_links(self):
        # b uses a within the area, and nothing uses e: both areas have boxes, but no link.
        src = source({"a": f"{LOGIC}/01-x", "b": f"{LOGIC}/02-y", "e": f"{SETS}/01-z"}, {"b": (["a"], ["a"])})
        self.assertEqual(area_overview.uses_across(src), {})
        self.assertEqual(area_overview.statements_of(src), {LOGIC: 2, SETS: 1})
        self.assertEqual(area_overview.dot(src).count("URL="), 2)
        self.assertNotIn("->", area_overview.dot(src))


class ArrowsTest(unittest.TestCase):
    def test_strong_links_are_drawn_and_the_strongest_of_each_area(self):
        uses = Counter({("p", "q"): 40, ("q", "p"): 30, ("p", "r"): 7, ("q", "r"): 5, ("s", "r"): 2})
        self.assertEqual(area_overview.arrows(uses, 30), {("p", "q"), ("q", "p"), ("p", "r"), ("s", "r")})
        self.assertEqual(area_overview.arrows(uses, 1), set(uses))

    def test_of_equally_strong_links_the_first_is_drawn(self):
        pairs = [("p", "r"), ("q", "r"), ("p", "q")]
        for order in (pairs, pairs[::-1]):
            self.assertEqual(area_overview.arrows(Counter({pair: 3 for pair in order}), 9),
                             {("p", "q"), ("p", "r")})

    def test_without_links_there_are_no_arrows(self):
        self.assertEqual(area_overview.arrows(Counter()), set())

    def test_the_threshold_is_exact(self):
        # Both ends of the link from p to q have a stronger one, so only its own uses can save it.
        for n, drawn in ((24, False), (25, True)):
            uses = Counter({("p", "q"): n, ("p", "r"): 90, ("s", "q"): 90})
            self.assertEqual(("p", "q") in area_overview.arrows(uses), drawn, n)
        self.assertEqual(area_overview.LEAST, 25)

    def test_the_strongest_link_of_an_area_may_come_in_or_go_out(self):
        for strongest in (("p", "q"), ("q", "p")):
            other = strongest[::-1]
            uses = Counter({strongest: 3, other: 2, ("q", "r"): 9, ("r", "s"): 9})
            self.assertIn(strongest, area_overview.arrows(uses))   # for p
            self.assertNotIn(other, area_overview.arrows(uses))    # another link, not the same one

    def test_every_triangle_of_areas(self):
        links = [("a", "b"), ("b", "c"), ("c", "a")]
        for weights in itertools.product((0, 1, 24, 25, 30), repeat=3):
            uses = Counter({link: n for link, n in zip(links, weights) if n})
            with self.subTest(weights):
                self.assertEqual(area_overview.arrows(uses), expected_arrows(uses, 25))
                turned = Counter(dict(reversed(uses.items())))
                self.assertEqual(area_overview.arrows(turned), area_overview.arrows(uses))


def rows(markup):
    """The rows of the table: the texts of the cells and the addresses of the links."""
    table = BeautifulSoup(markup, "html.parser").select_one(".area-links table")
    return [([c.get_text() for c in tr.select("th, td")], [a["href"] for a in tr.select("a")])
            for tr in table.select("tbody tr")]


class TableTest(unittest.TestCase):
    def table(self, uses):
        return rows(area_overview.dependency_table(uses, area_overview.arrows(uses)))

    def test_a_link_without_an_arrow_is_in_the_table(self):
        # The third link closes a cycle of the areas, and each of its ends has a stronger one.
        uses = Counter({(ORDER, LOGIC): 30, (LOGIC, SETS): 30, (SETS, ORDER): 1})
        self.assertNotIn((SETS, ORDER), area_overview.arrows(uses))
        logic, sets, order = (layout.PART_TITLE[part] for part in (LOGIC, SETS, ORDER))
        self.assertEqual([cells for cells, _ in self.table(uses)],
                         [[logic, sets, "30", "Yes"], [sets, order, "1", "No"], [order, logic, "30", "Yes"]])

    def test_the_least_number_of_uses_and_both_directions(self):
        uses = Counter({(LOGIC, SETS): 1234, (SETS, LOGIC): 24, (ORDER, LOGIC): 25, (ORDER, SETS): 26})
        self.assertEqual([cells[2:] for cells, _ in self.table(uses)],
                         [["1,234", "Yes"], ["24", "No"], ["25", "Yes"], ["26", "Yes"]])

    def test_the_arrows_decide_the_last_column_and_not_the_rows(self):
        uses = Counter({(LOGIC, SETS): 1234, (SETS, LOGIC): 24, (ORDER, SETS): 1})
        for drawn in (set(), {(SETS, LOGIC)}, set(uses), {(ORDER, LOGIC)}):   # the last is no link
            table = rows(area_overview.dependency_table(uses, drawn))
            self.assertEqual([cells[2] for cells, _ in table], ["1,234", "24", "1"])
            self.assertEqual([cells[3] == "Yes" for cells, _ in table], [link in drawn for link in sorted(uses)])

    def test_the_areas_link_to_their_graphs(self):
        (_, links), = self.table(Counter({(LOGIC, SETS): 1}))
        self.assertEqual(links, [f"../depgraph/{depgraph.slug(part)}/" for part in (LOGIC, SETS)])

    def test_without_links_the_table_is_empty(self):
        self.assertEqual(self.table(Counter()), [])

    def test_titles_are_escaped(self):
        with mock.patch.dict(layout.PART_TITLE, {LOGIC: "Sets & <b>logic</b>"}):
            (cells, _), = self.table(Counter({(LOGIC, SETS): 1}))
        self.assertEqual(cells[0], "Sets & <b>logic</b>")


class PageTest(unittest.TestCase):
    """The text around the drawing."""

    # From LOGIC to SETS 30 uses, from ORDER to LOGIC 30, and from SETS to ORDER one.
    CYCLE = source({**{f"l{i}": f"{LOGIC}/01-x" for i in range(30)}, **{f"s{i}": f"{SETS}/01-y" for i in range(30)},
                    **{f"o{i}": f"{ORDER}/01-z" for i in range(30)}, "o": f"{ORDER}/02-z"},
                   {**{f"s{i}": ([f"l{i}"], [f"l{i}"]) for i in range(30)},
                    **{f"l{i}": ([], [f"o{i}"]) for i in range(30)}, "o": (["s0"], [])})

    def page(self, src=CYCLE):
        return BeautifulSoup(area_overview.page(src, "<svg></svg>"), "html.parser")

    def test_it_warns_of_a_cycle_that_the_drawing_does_not_show(self):
        uses = area_overview.uses_across(self.CYCLE)
        self.assertEqual(uses, {(LOGIC, SETS): 30, (ORDER, LOGIC): 30, (SETS, ORDER): 1})
        self.assertEqual(area_overview.arrows(uses), {(LOGIC, SETS), (ORDER, LOGIC)})
        notice, = self.page().select(".area-notice")
        self.assertIn("shows 2 of the 3 links between the areas. It can hide paths and cycles", notice.get_text())
        self.assertEqual(len(rows(str(self.page()))), 3)

    def test_it_does_not_warn_when_every_link_is_drawn(self):
        notice, = self.page(SMALL).select(".area-notice")
        self.assertIn("shows every link between the areas (1 link)", notice.get_text())
        self.assertNotIn("hide", notice.get_text())

    def test_the_links_within_the_page_move_the_focus(self):
        page = self.page()
        within = [a["href"] for a in page.select('a[href^="#"]')]
        self.assertEqual(within, ["#area-dependencies", "#after-area-links", "#area-graph"])
        order = [el.get("id") or el["href"] for el in page.find_all(True) if el.get("id") or el.get("href") in within]
        self.assertEqual(order, ["#area-dependencies", "area-graph", "area-dependencies", "#after-area-links",
                                 "area-links-caption", "after-area-links", "#area-graph"])
        for href in within:
            self.assertIn("tabindex", page.select_one(href).attrs, href)

    def test_it_leads_to_the_statements_and_to_their_data(self):
        links = [a["href"] for a in self.page().select("p > a[href]")]
        for address in ("/depgraph/", "/proof-tree/", "/proof-tree/graph.json"):
            self.assertIn(layout.SITE + address, links)

    def test_the_list_of_the_graphs_by_area_leads_to_the_table(self):
        links = [a["href"] for a in BeautifulSoup(depgraph.INDEX, "html.parser").select('a[href*="graph.html"]')]
        self.assertEqual(links, ["../latex/graph.html#area-dependencies", "../latex/graph.html"])


class DotTest(unittest.TestCase):
    def test_boxes_and_arrows(self):
        dot = area_overview.dot(source({**{s["label"]: s["file"] for s in SMALL["statements"]},
                                        "e": f"{ORDER}/01-w"}, {"c": (["a"], []), "e": (["c"], [])}))
        self.assertRegex(dot, rf'"{ORDER}" \[label="[^"]*\\n1", .*: 1 statement\. Open')
        self.assertRegex(dot, rf'"{LOGIC}" \[label="[^"]*\\n2", .*: 2 statements\. Open')
        self.assertIn(f'tooltip="{layout.PART_TITLE[SETS]} uses {layout.PART_TITLE[LOGIC]}: 1 time"', dot)
        self.assertEqual(dot.count(" -> "), 2)
        self.assertEqual(dot.count("URL="), 3)


class PointerTest(unittest.TestCase):
    def test_each_arrow_gets_a_wide_unseen_line_and_the_rest_stays(self):
        box = '<path fill="#e4ebf4" stroke="#2e4a6b" d="M9,9"/>'
        arrow = '<path fill="none" stroke="#6b7785" stroke-width="0.8" d="M1,2C3,4 5,6 7,8"/>'
        svg = f"<svg>{box}{arrow}<polygon/></svg>"
        wide = '<path fill="none" stroke="transparent" stroke-width="10" d="M1,2C3,4 5,6 7,8"/>'
        self.assertEqual(area_overview.easy_to_point_at(svg), f"<svg>{box}{wide}{arrow}<polygon/></svg>")


class EncyclopaediaTest(unittest.TestCase):
    """The graph of the encyclopaedia as it is."""

    @classmethod
    def setUpClass(cls):
        cls.src = site_map.read(ROOT / "latex")
        cls.dot = area_overview.dot(cls.src)
        cls.boxes = dict(re.findall(r'^"([^"]+)" \[label="[^"]*", URL="([^"]*)"', cls.dot, re.M))
        cls.drawn = re.findall(r'^"([^"]+)" -> "([^"]+)"', cls.dot, re.M)

    def test_every_area_with_statements_has_a_box_that_opens_its_graph(self):
        with_graph = {part for part, _, _ in layout.PARTS
                      if depgraph.area_data(self.src, {}, {}, part, "0" * 40)["nodes"]}
        self.assertEqual(set(self.boxes), with_graph)
        for part, url in self.boxes.items():
            self.assertEqual(url, f"../depgraph/{depgraph.slug(part)}/")

    def test_every_area_with_a_link_has_an_arrow(self):
        linked = {area for pair in area_overview.uses_across(self.src) for area in pair}
        self.assertEqual({area for pair in self.drawn for area in pair}, linked)
        self.assertLessEqual(linked, set(self.boxes))

    def test_the_source_of_the_graph_is_the_same_in_every_build(self):
        turned = {**self.src, "statements": self.src["statements"][::-1],
                  "deps": dict(reversed(self.src["deps"].items()))}
        self.assertEqual(area_overview.dot(turned), self.dot)
        self.assertEqual(area_overview.page(turned, ""), area_overview.page(self.src, ""))

    def test_the_table_has_every_link_and_says_which_are_drawn(self):
        uses = area_overview.uses_across(self.src)
        table = rows(area_overview.page(self.src, ""))
        part_at = {url: part for part, url in self.boxes.items()}
        pairs = [tuple(part_at[url] for url in links) for _, links in table]
        self.assertEqual(pairs, sorted(uses))
        self.assertEqual([cells[2] for cells, _ in table], [f"{uses[pair]:,}" for pair in pairs])
        self.assertEqual({pair for pair, (cells, _) in zip(pairs, table) if cells[3] == "Yes"}, set(self.drawn))

    def test_the_table_agrees_with_the_graphs_by_area(self):
        """The graph of an area lists with each statement what it uses in other areas."""
        graphs = {part: depgraph.area_data(self.src, {}, {}, part, "0" * 40) for part, _, _ in layout.PARTS}
        self.assertEqual(sorted(n["id"] for data in graphs.values() for n in data["nodes"]),
                         sorted(s["label"] for s in self.src["statements"]))   # those without a link, too
        found = Counter((area, layout.PART_TITLE[part]) for part, data in graphs.items() for n in data["nodes"]
                        for area, _ in {(x["area"], x["label"]) for x in n["ext"]})
        table = [cells for cells, _ in rows(area_overview.page(self.src, ""))]
        self.assertEqual({(used, user): n for used, user, n, _ in table}, {link: f"{n:,}" for link, n in found.items()})

    def test_the_arrows_are_the_strong_links_and_the_strongest_of_each_area(self):
        self.assertEqual(set(self.drawn), expected_arrows(area_overview.uses_across(self.src), area_overview.LEAST))

    @unittest.skipUnless(shutil.which("dot"), "needs Graphviz")
    def test_graphviz_draws_each_arrow_once(self):
        svg = subprocess.run(["dot", "-Tsvg"], input=self.dot, capture_output=True, text=True, encoding="utf-8",
                             check=True).stdout
        found = re.findall(r'<g id="edge\d+" class="edge">\s*<title>([^<]+)</title>', svg)
        self.assertEqual(sorted(tuple(html.unescape(t).split("->")) for t in found), sorted(self.drawn))

    def test_the_page_says_that_links_are_missing_and_leads_to_the_table_and_back(self):
        page = BeautifulSoup(area_overview.page(self.src, "<svg></svg>"), "html.parser")
        shown = f"{len(self.drawn):,} of the {len(area_overview.uses_across(self.src)):,} links"
        warning, = [p for p in page.select("p") if shown in p.get_text()]
        self.assertEqual(warning.a["href"], "#area-dependencies")
        self.assertEqual(warning.find_next_sibling()["id"], "area-graph")   # the next stop of the Tab key
        for a in page.select('a[href^="#"]'):
            self.assertEqual(len(page.select(a["href"])), 1, a)
        self.assertIsNotNone(page.select_one('#area-dependencies ~ p a[href="#area-graph"]'))

    def test_the_graph_and_the_table_scroll_from_the_keyboard_and_have_names(self):
        page = BeautifulSoup(area_overview.page(self.src, "<svg></svg>"), "html.parser")
        graph, table = page.select('[role="region"][tabindex="0"]')
        self.assertTrue(graph["aria-label"] and graph.svg)
        self.assertEqual(table["aria-labelledby"], table.caption["id"])
        self.assertEqual(len(table.select('thead th[scope="col"]')), 4)
        self.assertEqual(len(table.select('tbody th[scope="row"]')), len(table.select("tbody tr")))


class InteractiveTest(unittest.TestCase):
    """The page in the place of the plugin's graph of all the statements."""
    def setUp(self):
        self.page = BeautifulSoup(area_overview.interactive(SMALL), "html.parser")

    def test_it_leads_to_each_view_and_to_the_graph_of_each_area_with_statements(self):
        links = [a["href"] for a in self.page.select("a")]
        self.assertEqual(links, ["../proof-tree/", "../depgraph/", "../atlas/", "graph.html",
                                 depgraph.area_url(LOGIC, ".."), depgraph.area_url(SETS, "..")])
        self.assertIn("4 statements", self.page.p.get_text())

    def test_it_draws_nothing_in_the_browser(self):
        self.assertEqual(self.page.select("script, svg"), [])

    def test_postprocess_does_not_keep_the_page_of_the_plugin(self):
        source = (ROOT / "latex" / "tools" / "postprocess.py").read_text(encoding="utf-8")
        self.assertIn("area_overview.interactive(sources)", source)
        self.assertNotIn("dg.read_text", source)


if __name__ == "__main__":
    unittest.main()
