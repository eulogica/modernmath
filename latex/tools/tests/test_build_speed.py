"""Tests of what keeps the build of the LaTeX version from growing with the square of the pages:
the parallel jobs, the frames, the look-up by id and the graphs of postprocess.py, and
plastex_site.py.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import importlib.util
import multiprocessing
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))  # postprocess adds formal/tools and msc/tools

with mock.patch.object(sys, "argv", ["postprocess.py", "unused"]):
    import postprocess  # noqa: E402
import plastex_site  # noqa: E402
import proof_tree_page  # noqa: E402

PAGE = """<html><head><title>T</title></head><body><nav class="toc"><a href="a.html">A</a></nav>
<div class="main-text"><h1 id="sec:a">A</h1><p id="twice">1</p><p id="twice">2</p></div>
<footer id="footnotes">F</footer></body></html>"""


def fail(message):
    raise SystemExit(message)


class ParallelTest(unittest.TestCase):
    def test_the_results_come_in_the_order_of_the_jobs(self):
        self.assertEqual(postprocess.in_parallel([lambda n=n: n * n for n in range(40)]),
                         [n * n for n in range(40)])

    def test_the_jobs_write_their_files(self):
        with tempfile.TemporaryDirectory() as folder:
            postprocess.in_parallel([lambda n=n: Path(folder, str(n)).write_text(str(n)) for n in range(9)])
            self.assertEqual(sorted(p.read_text() for p in Path(folder).iterdir()), [str(n) for n in range(9)])

    def test_a_job_that_ends_the_build_ends_it(self):
        # draw() ends the build with sys.exit when a drawing hangs: the build must not wait for
        # the process that has gone.
        jobs = [lambda: 1, lambda: fail("error: Graphviz had not finished"), lambda: 3]
        with self.assertRaises(SystemExit) as end:
            postprocess.in_parallel(jobs)
        self.assertIn("Graphviz", str(end.exception))

    def test_without_fork_the_jobs_run_in_turn(self):
        done = []
        with mock.patch.object(multiprocessing, "get_all_start_methods", return_value=["spawn"]):
            postprocess.in_parallel([lambda n=n: done.append(n) for n in range(5)])
        self.assertEqual(done, list(range(5)))  # in this process, so the changes stay


class PageTest(unittest.TestCase):
    def setUp(self):
        self.page = BeautifulSoup(PAGE, "html.parser")

    def test_a_frame_is_the_page_without_its_text(self):
        frame = postprocess.frame_of(self.page)
        self.assertEqual(frame.find("div", class_="main-text").contents, [])
        self.assertEqual(str(frame.find("nav")), str(self.page.find("nav")))
        self.assertEqual(str(frame.find("footer")), str(self.page.find("footer")))
        self.assertIsNotNone(self.page.find(id="sec:a"))  # the page itself keeps its text

    def test_the_first_element_with_an_id_counts(self):
        found = postprocess.by_id(self.page)
        self.assertEqual(set(found), {"sec:a", "twice", "footnotes"})
        for name, el in found.items():
            self.assertIs(el, self.page.find(id=name))


def reached_without(edges, u, v):
    """Whether a way of the graph leads from u to v without the edge (u, v), edge by edge."""
    seen, stack = set(), [u]
    while stack:
        x = stack.pop()
        for a, b in edges:
            if a == x and (a, b) != (u, v) and b not in seen:
                seen.add(b)
                stack.append(b)
    return v in seen


class GraphTest(unittest.TestCase):
    def test_an_edge_stays_when_no_other_way_leads_along_it(self):
        chain = {("a", "b"), ("b", "c"), ("c", "d")}
        self.assertEqual(postprocess.transitive_reduction(chain | {("a", "c"), ("a", "d")}), chain)
        self.assertEqual(postprocess.transitive_reduction(set()), set())

    def test_two_results_that_rest_on_each_other_keep_their_edges(self):
        # The formalisations have such pairs: a statement may have several declarations.
        both = {("a", "b"), ("b", "a")}
        self.assertEqual(postprocess.transitive_reduction(both), both)

    def test_graphs_with_and_without_cycles(self):
        choose = random.Random(2026)
        for _ in range(400):
            size = choose.randint(2, 9)
            edges = {(choose.randrange(size), choose.randrange(size)) for _ in range(choose.randint(1, 3 * size))}
            self.assertEqual(postprocess.transitive_reduction(edges),
                             {(u, v) for u, v in edges if not reached_without(edges, u, v)}, edges)

    def test_main_results_are_the_theorems_that_nothing_uses(self):
        kinds = {"thm:top": "Theorem", "thm:used": "Theorem", "thm:proof": "Theorem", "thm:remarked": "Theorem",
                 "thm:self": "Theorem", "prop:top": "Proposition", "rem:r": "Remark"}
        items = {label: {"kind": kind} for label, kind in kinds.items()}
        uses = {"thm:top": ["thm:used"], "rem:r": ["thm:remarked"], "thm:self": ["thm:self"]}
        self.assertEqual(proof_tree_page.main_results(items, uses, {"prop:top": ["thm:proof"]}),
                         ["thm:top", "thm:remarked", "thm:self"])


class DocumentTest(unittest.TestCase):
    def test_the_document_is_looked_for_once_and_everything_else_each_time(self):
        asked = []

        class Document:
            nodes = []

            def getElementsByTagName(self, name):
                asked.append(name)
                return list(self.nodes)

        plastex_site.find_document_once(Document)
        document = Document()
        self.assertEqual(document.getElementsByTagName("document"), [])  # not there yet: not kept
        document.nodes = ["the environment"]
        for _ in range(3):
            self.assertEqual(document.getElementsByTagName("document"), ["the environment"])
            document.getElementsByTagName("theorem")
        self.assertEqual(asked, ["document", "document", "theorem", "theorem", "theorem"])
        self.assertEqual(Document().getElementsByTagName("document"), [])  # another document

    @unittest.skipUnless(importlib.util.find_spec("plasTeX"), "plasTeX is not installed")
    def test_plastex_still_looks_for_the_document_in_every_page(self):
        # If its layout no longer does, plastex_site.py is not needed.
        import plasTeX
        layout = Path(plasTeX.__file__).parent / "Renderers/HTML5/Themes/default/default-layout.jinja2"
        self.assertIn("obj.ownerDocument.getElementsByTagName('document')", layout.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
