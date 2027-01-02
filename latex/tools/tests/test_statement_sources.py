"""Tests of the sources of the statements (statement_sources.py): the lines \\earliest, \\origin,
\\othername, \\othermeaning, \\otherhypotheses and \\flawed, their rows on both sites, and what may
rest on them.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import importlib.util
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
for folder in ("latex", "msc", "formal"):
    sys.path.insert(0, str(ROOT / folder / "tools"))

import layout  # noqa: E402
import statement_sources as sources  # noqa: E402
import status  # noqa: E402

site_map = sources.site_map
spec = importlib.util.spec_from_file_location("myst_site_map", ROOT / "myst" / "tools" / "site_map.py")
myst_site_map = importlib.util.module_from_spec(spec)
spec.loader.exec_module(myst_site_map)
with mock.patch.object(sys, "argv", ["postprocess.py", "unused"]):
    import postprocess  # noqa: E402

TEXT = r"""\label{thm:a}\uses{def:b}
\earliest{\cite[\S~3, p.~88]{Old}}
\origin{\cite[Theorem~2.1(1)]{Book} for $x\in[0,1)$; see also \cite{Survey}}
\source{\cite[Lemma~3]{Used}}
\othername{\cite[p.~4]{Paper}, as the \emph{first} lemma}
\otherhypotheses{\cite[Satz~1]{Preprint} for compact spaces (with $x=0$; the rest is open)}
\flawed{\cite[Theorem~9]{Wrong}: the case $x=0$ is missing, as \cite[p.~2]{Review} says}
Every space is a space."""
KNOWN = {"Old", "Book", "Survey", "Used", "Paper", "Preprint", "Wrong", "Review"}
TYPES = {k: "article" for k in KNOWN} | {"Preprint": "misc"}


class RowsTest(unittest.TestCase):
    def test_the_rows_of_a_statement(self):
        rows = sources.rows(TEXT)
        self.assertEqual([title for title, _ in rows],
                         ["Sources", "Other names", "Other hypotheses", "Flawed or incomplete proofs"])
        said = [sources.markdown(row) for _, row in rows]
        self.assertEqual(said[0], "[Old], §3, p. 88 (earliest source found); "
                                  "[Book], Theorem 2.1(1) for $x\\in[0,1)$; see also [Survey]")
        self.assertEqual(said[1], "[Paper], p. 4, as the first lemma")
        self.assertEqual(said[3], "[Wrong], Theorem 9: the case $x=0$ is missing, as [Review], p. 2 says")
        self.assertNotIn("Used", " ".join(said))   # the proof tree shows it

    def test_quotation_marks_and_degrees(self):
        row = sources.rows(r"\origin{\cite[Section~1, $1^\circ$, ``Lasalle's Principle'']{Book}, "
                           r"the ``case $x=0$'' of \cite[Theorem~3.2'']{Old}}")[0][1]
        self.assertEqual(sources.markdown(row), "[Book], Section 1, 1°, “Lasalle’s Principle”, "
                                                "the “case $x=0$” of [Old], Theorem 3.2’’")

    def test_a_statement_without_sources_has_no_row(self):
        self.assertEqual(sources.rows(r"\source{\cite[Lemma~3]{Used}} Every space is a space."), [])

    def test_the_myst_page(self):
        row = sources.myst(sources.rows(TEXT)[0][1])
        self.assertTrue(row.startswith("{cite:t}`Old`, §3, p. 88 (earliest source found); {cite:t}`Book`, "))
        self.assertIn("for $x\\in[0,1)$; see also {cite:t}`Survey`", row)
        self.assertEqual(sources.myst(sources.pieces(r"\cite[Satz~1*]{A} [a_b]")), "{cite:t}`A`, Satz 1\\* \\[a\\_b\\]")

    def test_the_latex_site(self):
        row = sources.html_text(sources.rows(TEXT)[2][1], lambda key: f"<a>{key}</a>")
        self.assertEqual(row, "<a>Preprint</a>, Satz 1 for compact spaces (with \\(x=0\\); the rest is open)")
        self.assertEqual(sources.html_text(sources.pieces(r"\cite[p.~1]{A} if $a<b$ & c"), str),
                         "A, p. 1 if \\(a&lt;b\\) &amp; c")

    def test_a_work_is_named_as_on_the_myst_site(self):
        for author, said in (("Ellis, Robert", "Ellis (1960)"), ("Robert Ellis", "Ellis (1960)"),
                             ("Irwin, Trevor and Solecki, S{\\l}awomir", "Irwin & Solecki (1960)"),
                             ("Mart{\\'\\i}nez, A. and B, C. and D, E.", "Martínez et al. (1960)"),
                             ("Hart, K. P. and others", "Hart et al. (1960)"),
                             ("{The Stacks Project Authors}", "The Stacks Project Authors (1960)")):
            self.assertEqual(sources.author_year(dict(author=author, year="1960")), said)
        self.assertEqual(sources.author_year(dict(editor="Kunen, K.", date="1984-01-02")), "Kunen (1984)")

    def test_the_title_of_the_box_names_what_it_holds(self):
        self.assertEqual([site_map.links_summary(lean, rows) for lean in (False, True) for rows in ([], [1])],
                         ["Dependencies and links", "Dependencies, links, and sources",
                          "Dependencies, links, and Lean", "Dependencies, links, Lean, and sources"])


class NothingRestsOnThemTest(unittest.TestCase):
    """The works of another name, meaning or hypothesis and of a flawed proof do not state the
    result as it stands, or do not prove it."""

    def read(self, text):
        page = ("\\section{A}\\label{sec:a}\n\\begin{theorem}[T]" + text + "\\end{theorem}\n"
                "\\begin{proof}Clear.\\end{proof}\n")
        with mock.patch.object(site_map.layout, "stems", lambda *_: ["x/01-a"]), \
             mock.patch.object(site_map.layout, "page_labels", lambda *_: {"x/01-a": "00A00.1"}), \
             mock.patch.object(Path, "read_text", lambda *_, **__: page):
            return site_map.read("latex")

    def test_the_works_that_count(self):
        statement = self.read(TEXT)["statements"][0]
        self.assertEqual(statement["cites"], ["Old", "Book", "Survey", "Used"])
        self.assertTrue(statement["cited"])
        self.assertEqual([k for k, _ in site_map.literature(TEXT)], ["Old", "Book", "Survey", "Used"])
        self.assertEqual(site_map.without_literature(TEXT).split(), ["\\label{thm:a}\\uses{def:b}", *"Every space is a space.".split()])

    def test_the_flag(self):
        def flag(text):
            with mock.patch.object(status.formal, "certified_labels", lambda: set()), \
                 mock.patch.object(status, "overrides", lambda: {}):
                return status.classify(self.read(text), links={}, types=TYPES)["thm:a"]
        self.assertEqual(flag(TEXT), "published")   # though the other hypotheses are in a preprint
        self.assertEqual(flag(TEXT.replace("{Survey}", "{Preprint}")), "preprint")
        self.assertIsNone(flag(r"\label{thm:a}\flawed{\cite[p.~1]{Wrong}: no proof of (2), \cite{Review}}"))
        self.assertEqual(flag(r"\label{thm:a}\earliest{\cite[p.~1]{Old}}"), "published")

    def test_the_proof_tree(self):
        page = "\\begin{theorem}[T]" + TEXT + "\\end{theorem}"
        with mock.patch.object(postprocess.layout, "stems", lambda *_: ["x/01-a"]), \
             mock.patch.object(Path, "read_text", lambda *_, **__: page):
            found = postprocess.source_dependencies()["thm:a"]
        self.assertEqual((found["cites"], found["quoted"]), ([("Used", "Lemma 3")], True))


class FaultsTest(unittest.TestCase):
    def faults(self, text, kind="theorem"):
        return sources.faults(kind, text, KNOWN)

    def test_lines_in_order(self):
        self.assertEqual(self.faults(TEXT), [])
        self.assertEqual(self.faults(r"\othermeaning{\cite{Paper} for regular spaces}", "definition"), [])
        self.assertEqual(self.faults(r"\source{\cite[Lemma~3]{Used}}", "proof"), [])
        self.assertEqual(self.faults(r"\flawed{\cite{Wrong}: (2) does not follow, noted by ModernMath}"), [])

    def test_the_example_of_the_guidelines_is_in_order(self):
        brief = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        example = re.search(r"```latex\n(\\begin\{theorem\}.*?)\\end\{theorem\}\n```", brief, re.S).group(1)
        self.assertEqual(sources.faults("theorem", example, set(site_map.cite_keys(example))), [])
        self.assertEqual({c for c, _ in sources.lines(example)},
                         {"earliest", "origin", "otherhypotheses", "flawed"})

    def test_a_work_known_only_from_another_one_is_no_source(self):
        brief = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        old = r"\earliest{\cite{Old}, according to \cite[p.~12]{Survey}}"
        self.assertIn(old.replace("{Old}", "{Old1890}").replace("{Survey}", "{Survey1980}"), brief)
        for command in site_map.COUNTED + site_map.BESIDE:
            line = old.replace("earliest", command)
            kinds = [k for k in ("theorem", "definition", "proof")
                     if (k != "proof" or command == "source")
                     and (k != "definition" or command not in sources.NOT_IN_DEFINITIONS)]
            for text in (line, line.replace("according to", "according\n  to"), line.replace("g to", "g~to"),
                         line.replace(", according", " for (1).\n  According"),
                         line.replace(r"\cite{Old},", "a letter to Old,\n "),
                         line.replace(r"{\cite{Old}", "{\\cite[p.~1]{Book} for (1);\n  \\cite{Old}")):
                for kind in kinds:
                    found = self.faults(text, kind)
                    if command == "flawed":   # it says who reports the fault (rule 4)
                        self.assertFalse([f for f in found if "according" in f], (text, found))
                        continue
                    self.assertEqual(len(found), 1, (kind, text, found))
                    self.assertTrue(found[0].startswith(f"\\{command}: \"according to\""), found)
                    self.assertIn("report it in the History", found[0])
            self.assertFalse([f for f in self.faults(line.replace("according to", "according as"))
                              if "according" in f])
        # Outside these lines the words are free, in a statement and in a proof.
        for kind in ("theorem", "proof"):
            self.assertEqual(self.faults("\\source{\\cite[Lemma~3]{Used}}\nThere are two cases, "
                                         "according to the sign of $x$.", kind), [])

    def test_a_remark_may_follow_the_works(self):
        for line in (r"\origin{\cite[p.~1]{Book}; \cite[p.~2]{Survey}; both for finite groups}",
                     r"\flawed{\cite[p.~1]{Book}: no proof of (2), as \cite{Survey} says; the result is true}"):
            self.assertEqual(self.faults(line), [])
        self.assertEqual(self.faults(r"\origin{both for finite groups; \cite[p.~1]{Book}}"),
                         ['\\origin: no work in "both for finite groups"'])

    def test_lines_out_of_order(self):
        for kind, text, said in (
                ("theorem", r"\origin{\cite{Unknown}}", "Unknown is not in the bibliography"),
                ("proof", r"\origin{\cite{Book}}", "stands in a proof"),
                ("definition", r"\flawed{\cite{Wrong}: no, \cite{Review}}", "in a definition"),
                ("definition", r"\otherhypotheses{\cite{Paper} for groups}", "in a definition"),
                ("theorem", r"\origin{}", "is empty"),
                ("theorem", r"\origin{Kelley's book}", "no work in"),
                ("theorem", r"\origin{\cite{Book}; ibid.}", "no work in"),
                ("theorem", r"\origin{\cite{Book} as in Theorem~\ref{thm:b}}", "\\ref outside a formula"),
                ("theorem", r"\origin{\cite{Book} for $x}", "does not end"),
                ("theorem", r"\earliest{\cite{Old}}", "no place in Old"),
                ("theorem", r"\othername{\cite[p.~4]{Paper}}", "say the other name in Paper"),
                ("theorem", r"\otherhypotheses{\cite{Paper} for groups; \cite{Book}}", "say the hypotheses in Book"),
                ("theorem", r"\flawed{\cite{Wrong}, \cite{Review}}", "say what is wrong with the proof in Wrong"),
                ("theorem", r"\flawed{\cite{Wrong}: case (2) is missing}", "no work that reports the fault in Wrong"),
                ("theorem", r"\earliest{\cite[p.~1]{Old}}\origin{\cite[p.~1]{Old}}", "leave it in \\earliest")):
            found = self.faults(text, kind)
            self.assertEqual(len(found), 1, (text, found))
            self.assertIn(said, found[0])

    def test_the_parts_of_a_line(self):
        self.assertEqual(sources.items(r"\cite{A} (a; b); \cite{B} $f(x;y)$; \cite{C}"),
                         [r"\cite{A} (a; b)", r"\cite{B} $f(x;y)$", r"\cite{C}"])

    def test_latex_knows_the_lines(self):
        """modernmath.tex defines each line for plasTeX, and literature.sty for pdfLaTeX."""
        main = (layout.LATEX / "modernmath.tex").read_text(encoding="utf-8")
        package = (layout.LATEX / "literature.sty").read_text(encoding="utf-8")
        commands = set(site_map.COUNTED + site_map.BESIDE)
        self.assertEqual(set(sources.ROWS) | {"source"}, commands)
        self.assertEqual(set(re.findall(r"\\let\\(\w+)\\lit@works", package)), commands)
        for command in commands:
            self.assertIn(f"\\newcommand{{\\{command}}}[1]{{}}", main)


class MystBlockTest(unittest.TestCase):
    def test_the_box_under_a_statement(self):
        context = object.__new__(myst_site_map.Context)
        context.components = {}
        context.deps, context.st, context.used_by, context.illustrated = {}, {"thm:a": {"text": TEXT}}, {}, {}
        context.flag, context.tags, context.order = {}, {"thm:a": "J000"}, {"thm:a": 0}
        block = context.block("thm:a")
        self.assertIn(":::{dropdown} Dependencies, links, and sources", block)
        at = [next(i for i, line in enumerate(block) if line.startswith(start)) for start in
              ("**Sources** {cite:t}`Old`", "**Other names** ", "**Other hypotheses** ",
               "**Flawed or incomplete proofs** ", "[Proof tree]")]
        self.assertEqual(at, sorted(at))
        context.st = {"thm:a": {"text": "Every space is a space."}}
        self.assertIn(":::{dropdown} Dependencies and links", context.block("thm:a"))


    def test_inputs_shared_with_a_proof_and_complementary_parts(self):
        context = object.__new__(myst_site_map.Context)
        context.st = {"thm:a": {"text": "Statement."},
                      "def:b": {"kind": "definition", "num": "1"},
                      "def:c": {"kind": "definition", "num": "2"}}
        context.used_by, context.illustrated, context.flag = {}, {}, {}
        context.tags, context.order = {"thm:a": "J000"}, {"def:b": 0, "def:c": 1}
        context.deps = {"thm:a": {"statement": ["def:b"], "proof": []}}
        context.components = {"thm:a": [dict(index=1, route=1, title="First", uses=["def:b"])]}
        block = "\n".join(context.block("thm:a"))
        self.assertEqual(block.count("<def-b>"), 2)
        self.assertIn("/explore/#tag=J000", block)
        context.components["thm:a"].append(dict(index=2, route=1, title="Second", uses=["def:c"]))
        block = "\n".join(context.block("thm:a"))
        self.assertLess(block.index("Route 1, P1 (First)"), block.index("Route 1, P2 (Second)"))
        self.assertEqual(block.count("<def-b>"), 2)
        self.assertEqual(block.count("<def-c>"), 1)


if __name__ == "__main__":
    unittest.main()
