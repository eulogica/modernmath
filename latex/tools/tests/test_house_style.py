"""Tests of the rules on people, works and links (AGENTS.md): the check of the entries
(latex/tools/house_style.py), the lines \\origin{...} and \\source{...} that the tools read, the
dropdown "History" of the MyST version (myst/tools/source_links.py), and the citations of its
pages, which lead to their references (myst/tools/head_tags.py).

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
for folder in ("latex", "msc", "myst"):
    sys.path.insert(0, str(ROOT / folder / "tools"))

import head_tags  # noqa: E402
import house_style  # noqa: E402
import layout  # noqa: E402

spec = importlib.util.spec_from_file_location("latex_site_map", ROOT / "latex" / "tools" / "site_map.py")
site_map = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site_map)
spec = importlib.util.spec_from_file_location("source_links", ROOT / "myst" / "tools" / "source_links.py")
source_links = importlib.util.module_from_spec(spec)
spec.loader.exec_module(source_links)

STEM = "54-general-topology/19-t0-t1-spaces"
NAMES = {"Glimm", "Kechris", "Becker", "Effros", "Borel", "Gao", "Łoś", "Vaught", "Hausdorff"}
TEX = r"""\section{A topic}\label{sec:a-topic}

A topic is a Borel set, by the Effros--Borel structure (Theorem~\ref{thm:a}).

\begin{theorem}[Glimm's theorem]\label{thm:a}
\uses{def:b}
\origin{\cite[Theorem~2.1]{A}}
\source{\cite[Lemma~3 and \S4]{B}; see also \cite{C}}
Every space is \href{https://modernmath.com/x/}{a space}.
\end{theorem}

\history

Glimm proved this \cite{A}, with a lemma of Gao \cite{B}; see also \cite{C}.

% formalisation-note

It is in \href{https://github.com/x}{Mathlib}, after \cite{D}.
"""
MYST = """---
description: "A topic is a Borel set."
---

(sec-a-topic)=
# A topic

A topic is a Borel set ({prf:ref}`thm-a`).

:::{prf:theorem} Glimm's theorem
:label: thm-a

Every space is [a space](https://modernmath.com/x/).
:::

% history

Glimm proved this {cite:p}`A`, with a lemma of Gao {cite:p}`B`; see also {cite}`C`.

% formalisation-note

It is in [Mathlib](https://github.com/x), after {cite}`D`.
"""


def found(tex=TEX, myst=MYST):
    """The rules that an entry with these two sources breaks, each with its words."""
    with tempfile.TemporaryDirectory() as tmp:
        for rel, text in ((layout.tex_rel(STEM), tex), (layout.myst_rel(STEM), myst)):
            path = Path(tmp) / rel
            path.parent.mkdir(parents=True)
            path.write_text(text, encoding="utf-8")
        with mock.patch.object(house_style.layout, "ROOT", Path(tmp)), \
             mock.patch.object(house_style, "WORKS_KNOWN", {"A", "B", "C", "E"}):
            return [(rule, words) for rule, _, _, words in house_style.check(STEM, NAMES)]


class HouseStyleTest(unittest.TestCase):
    def test_an_entry_in_line(self):
        self.assertEqual(found(), [])

    def test_a_citation_belongs_to_the_history(self):
        self.assertEqual([r for r, _ in found(TEX.replace("Every space", "By \\cite{A}, every space"))], ["cite"])
        self.assertEqual([r for r, _ in found(myst=MYST.replace("Every space", "By {cite}`A`, every space"))],
                         ["cite"])

    def test_the_text_speaks_of_no_work(self):
        for said in ("This preprint has not been refereed.", "It is so in Mathlib.", "In 1910 it was open.",
                     "Many authors ask for more."):
            self.assertIn("work", [r for r, _ in found(TEX.replace("Every space", said + " Every space"))], said)

    def test_a_link_goes_to_modernmath(self):
        outside = [("https://modernmath.com/x/", "https://doi.org/10.1/x")] * 2
        self.assertEqual([r for r, _ in found(TEX.replace(*outside[0]), MYST.replace(*outside[1]))],
                         ["link", "link"])
        self.assertEqual([r for r, _ in found(TEX.replace("this \\cite{A}", "this \\cite{A}, \\url{https://x.org}"))],
                         ["link"])

    def test_the_history_is_there_and_cites_what_the_statements_come_from(self):
        cut = TEX[:TEX.index("\\history")] + TEX[TEX.index("% formalisation"):]
        self.assertEqual(found(cut), [("history", "no History")])
        self.assertEqual(found(TEX.replace(" \\cite{B};", ";"), MYST.replace(" {cite:p}`B`;", ";")),
                         [("history", "B is not cited in the History")])
        # The box under the statement names the works of the other lines.
        for line in ("\\origin{\\cite[Theorem~2.1]{A}; \\cite[p.~1]{E}}",
                     "\\origin{\\cite[Theorem~2.1]{A}}\n\\otherhypotheses{\\cite[p.~1]{E} for groups}"):
            self.assertEqual(found(TEX.replace("\\origin{\\cite[Theorem~2.1]{A}}", line)), [])
        self.assertEqual(found(myst=MYST.replace("; see also {cite}`C`", "")),
                         [("history", "the versions of the History cite different works: C")])
        self.assertEqual([r for r, _ in found(TEX.replace("Glimm proved", "\\begin{itemize}\\item Glimm proved"))],
                         ["history"])

    def test_the_sources_of_a_statement_are_in_order(self):
        self.assertEqual(found(TEX.replace("\\origin{", "\\flawed{\\cite[p.~1]{E}: no proof of (2)}\n\\origin{")),
                         [("sources", "\\flawed: no work that reports the fault in E")])
        self.assertEqual(found(TEX.replace("[Theorem~2.1]{A}", "[Theorem~2.1]{Z}")),
                         [("sources", "\\origin: Z is not in the bibliography")])

    def test_a_work_known_only_from_another_one_is_in_the_history(self):
        proof = "\\end{theorem}\n\\begin{proof}\n\\source{\\cite[p.~1]{B}%s}\nTwo cases, according to $x$.\n\\end{proof}"
        said = " of 1900,\n  according to \\cite[p.~2]{C}"
        for tex, line in ((TEX.replace("[Theorem~2.1]{A}", "[Theorem~2.1]{A}" + said), "\\origin"),
                          (TEX.replace("; see also \\cite{C}}", said + "}"), "\\source"),
                          (TEX.replace("\\end{theorem}", proof % said), "\\source")):
            self.assertEqual([(rule, words.split(": a work")[0]) for rule, words in found(tex)],
                             [("sources", line + ": \"according to\"")])
        self.assertEqual(found(TEX.replace("\\end{theorem}", proof % "")), [])
        self.assertEqual(found(TEX.replace("\\cite{B}; see also", "\\cite{B}, according\nto"),
                               MYST.replace("`B`; see also", "`B`, according\nto")), [])

    def test_a_title_says_what_the_statement_is_about(self):
        for title in ("Becker--Kechris", "Kechris", "Theorem~2.1", "Glimm, Theorem 4"):
            self.assertIn("title", [r for r, _ in found(TEX.replace("Glimm's theorem", title))], title)
        for title in ("Borel sets", "The Becker--Kechris theorem", "$F_\\sigma$"):
            self.assertEqual(found(TEX.replace("Glimm's theorem", title)), [], title)

    def test_people_are_named_only_in_the_names_of_objects(self):
        people = house_style.Names(NAMES)
        for text in ("Kechris proved this.", "This is due to Glimm.", "by a theorem of Becker and Kechris, it",
                     "in Gao's proof of it", "the test of \\L{}o\\'s and Vaught, a", "following Kechris (1995), we",
                     "a result of Glimm – it is new",
                     "Glimm's theorem, which Effros extended", "a result of Becker–Kechris."):
            self.assertEqual(len(list(people.credits(house_style.words_of(text)))), 1, text)
        for text in ("a Borel set", "the Becker--Kechris theorem", "the Becker–Kechris theorem and", "Vaught's conjecture", "it is Hausdorff.",
                     "Hausdorff and regular", "the \\L{}o\\'s--Vaught test", "a Borel $\\sigma$-algebra",
                     "\\label{thm:kechris} \\uses{thm:Kechris}", "Effros Borel spaces",
                     "the Glimm–Bonnet formula for", "the Glimm--Bonnet formula for"):
            self.assertEqual(list(people.credits(house_style.words_of(text))), [], text)

    def test_a_list_of_surnames_has_the_serial_comma(self):
        people = house_style.Names(NAMES)
        for text in ("a lemma of Gao, Becker and Kechris", "the paper of Gao, Becker\nand Vaught",
                     "sets of Glimm, Effros, Gao or Vaught"):
            self.assertEqual(len(list(people.commas(house_style.words_of(text)))), 1, text)
        for text in ("a lemma of Gao, Becker, and Kechris", "a lemma of Becker and Kechris",
                     "according to Gao, Becker and Kechris proved it",
                     "According to Vaught and Gao, Becker and Kechris proved it", "for Borel sets, Becker and Kechris prove it"):
            self.assertEqual(list(people.commas(house_style.words_of(text))), [], text)
        self.assertEqual([r for r, _ in found(TEX.replace("a lemma of Gao", "a lemma of Gao, Becker and Kechris"),
                                              MYST.replace("a lemma of Gao", "a lemma of Gao, Becker and Kechris"))],
                         ["comma", "comma"])
        # a title of MSC2020 is quoted as it is
        quoted = "\n% begin mathlib (msc/tools/mathlib.py)\nIntegrals of Gao, Becker and Kechris type\n% end mathlib\n"
        self.assertEqual(found(TEX + quoted, MYST + quoted), [])

    def test_the_tools_write_lists_with_the_serial_comma(self):
        for items, said in (([], ""), (["A"], "A"), (["A", "B"], "A and B"), (["A", "B", "C"], "A, B, and C")):
            self.assertEqual(layout.series(iter(items)), said)


    def test_a_description_may_name_a_theorem_after_two_people(self):
        named = MYST.replace("A topic is a Borel set.\"", "Borel sets, with the Becker–Kechris theorem and Glimm's theorem.\"")
        self.assertNotEqual(named, MYST)
        self.assertEqual(found(myst=named), [])


class LiteratureTest(unittest.TestCase):
    def test_the_lines_are_read_and_left_out_of_the_text(self):
        self.assertEqual(site_map.literature(TEX), [("A", "Theorem 2.1"), ("B", "Lemma 3 and §4"), ("C", "")])
        text = site_map.without_literature(TEX)
        self.assertNotIn("Lemma~3", text)
        self.assertIn("\\uses{def:b}\n\n\nEvery space", text)


class MystPageTest(unittest.TestCase):
    def test_the_history_has_a_dropdown_right_before_the_foot(self):
        for note in (True, False):
            with tempfile.TemporaryDirectory() as tmp:
                page = Path(tmp) / layout.myst_rel(STEM)
                page.parent.mkdir(parents=True)
                page.write_text(MYST if note else MYST[:MYST.index("% formalisation")], encoding="utf-8")
                with mock.patch.object(source_links, "ROOT", Path(tmp)), \
                     mock.patch.object(source_links.layout, "myst_pages", lambda: [page]), \
                     mock.patch.object(source_links.layout, "stem_of_myst", lambda p: STEM), \
                     mock.patch.object(source_links.dates, "modified", lambda: {}):
                    source_links.main()
                    once = page.read_text(encoding="utf-8")
                    source_links.main()
                self.assertEqual(page.read_text(encoding="utf-8"), once)
                body, foot = once.split("\n---\n\n::::{dropdown} History\n\n")
                self.assertNotIn("Glimm proved", body)
                past, rest = foot.split("\n::::\n\n::::{dropdown} ")
                self.assertTrue(past.startswith("Glimm proved this"))
                self.assertTrue(rest.startswith("References\n"))
                self.assertEqual("[Mathlib]" in rest, note)
                self.assertNotIn("% history", once)

    def test_citations_lead_to_the_references_of_the_page(self):
        body = ('<cite class=""><a href="https://doi.org/1" target="_blank" rel="noreferrer" class="hover-link">A'
                '</a></cite> <cite><a href="https://doi.org/2" class="hover-link">B</a></cite>'
                '<section id="references"><ol><li class="myst-bibliography-item break-words" id="cite-A">A. '
                '<a target="_blank" href="https://doi.org/1">1</a></li></ol></section>')
        made = head_tags.cites_inside(body)
        self.assertIn('<cite class=""><a href="#cite-A" class="hover-link">A</a></cite>', made)
        self.assertIn('<a target="_blank" href="https://doi.org/1">1</a>', made)
        # A work below "Show all": to the list, where the script CITES opens the rest.
        self.assertIn('<cite><a href="#references" data-work="https://doi.org/2" class="hover-link">B</a></cite>', made)
        self.assertEqual(head_tags.cites_inside(made), made)
        alone = '<cite><a href="https://doi.org/2" class="hover-link">B</a></cite>'
        self.assertEqual(head_tags.cites_inside(alone), alone)  # a page without references

    def test_the_list_of_works_is_called_bibliography(self):
        """In the page and in the script of the theme alike, or React would draw the page anew."""
        page = ('<section id="references"><header class="myst-bibliography-header group">References'
                '<a href="#references" title="Link to References" aria-label="Link to References">¶</a></header>')
        made = head_tags.bibliography_heading(page)
        self.assertEqual(made, page.replace(">References<", ">Bibliography<").replace("to References", "to Bibliography"))
        self.assertIn('id="references"', made)  # the anchor stays
        script = ("(`section`,{id:`references`,children:[(0,B.jsxs)(`header`,{className:`myst-bibliography-header "
                  "group`,children:[`References`,(0,B.jsx)(g,{id:`references`,title:`Link to References`,hover:!0})]})]})")
        with tempfile.TemporaryDirectory() as tmp:
            asset = Path(tmp) / "_assets" / "theme.js"
            asset.parent.mkdir()
            for text in (script, script.replace("`", '"')):
                asset.write_text(text, encoding="utf-8")
                for _ in range(2):  # the second time changes nothing
                    self.assertTrue(head_tags.rename_bibliography(Path(tmp)))
                    self.assertEqual(asset.read_text(encoding="utf-8"),
                                     text.replace("References", "Bibliography"))
            other = script.replace("children:[`References`", "children:[title")
            asset.write_text(other, encoding="utf-8")
            self.assertFalse(head_tags.rename_bibliography(Path(tmp)))
            self.assertEqual(asset.read_text(encoding="utf-8"), other)

    def test_the_breadcrumb_links_to_the_pages_that_the_menu_opens(self):
        """In the page and in the scripts of the theme alike, as with the list of works."""
        area, sub = "https://modernmath.com/msc/03-XX/", "https://modernmath.com/msc/03Cxx/"
        addresses = {"Mathematical logic and foundations": area, "03Cxx Model theory": sub}
        item = '<li><span class="flex items-center"><span class="truncate max-w-[12rem]">{}</span></span></li>'
        link = '<li><a class="myst-breadcrumbs-link flex" href="{}"><span class="truncate max-w-[12rem]">{}</span></a></li>'
        nav = ('<nav aria-label="Breadcrumb" class="myst-breadcrumbs mr-2"><ol><li><a class="myst-breadcrumbs-link flex" '
               'href="/">M</a></li>{}{}{}<li><span aria-current="page" class="flex items-center text-myst-text"><span '
               'class="truncate max-w-[12rem]">03Cxx Model theory</span></span></li></ol></nav>')
        subject = item.format("03C07 Basic properties")
        page = nav.format(*map(item.format, addresses), subject) + item.format("03Cxx Model theory")
        made = head_tags.breadcrumb_links(page, addresses)
        self.assertEqual(made, nav.format(*(link.format(to, title) for title, to in addresses.items()), subject)
                         + item.format("03Cxx Model theory"))
        self.assertEqual(head_tags.breadcrumb_links(made, addresses), made)

        data = ("function getBreadcrumbs(e,t,n){var r;if(!n||!e)return[];let p=e=>e.short_title||e.title,"
                "m=e=>({title:p(e),path:e.path}),E=[];return E}")
        links = "n.path&&!a?(0,B.jsx)(t,{prefetch:`intent`,to:n.path,className:`myst-breadcrumbs-link flex`,children:o}):o"
        with tempfile.TemporaryDirectory() as tmp:
            one, two = Path(tmp) / "_assets" / "a.js", Path(tmp) / "_assets" / "b.js"
            one.parent.mkdir()
            one.write_text(data, encoding="utf-8")
            two.write_text(links, encoding="utf-8")
            for _ in range(2):  # the second time changes nothing
                self.assertTrue(head_tags.link_breadcrumbs(Path(tmp)))
                self.assertEqual(one.read_text(encoding="utf-8"),
                                 data.replace("path:e.path}", "path:e.path??e.url,reload:!e.path&&!!e.url}"))
                self.assertEqual(two.read_text(encoding="utf-8"),
                                 links.replace("to:n.path", "reloadDocument:n.reload,to:n.path"))
            one.write_text(data, encoding="utf-8")
            two.write_text("another theme", encoding="utf-8")
            self.assertFalse(head_tags.link_breadcrumbs(Path(tmp)))  # neither script changes alone
            self.assertEqual(one.read_text(encoding="utf-8"), data)


if __name__ == "__main__":
    unittest.main()
