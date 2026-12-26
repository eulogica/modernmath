"""Tests of latex/tools/check_myst.py, which finds LaTeX outside formulas in the MyST pages, by
the rules of mystmd for what is a formula, and text after a list that MyST shows in its last item.
The pages themselves are checked by the build workflow.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import check_myst  # noqa: E402

# A page with much of what the pages of ModernMath use, and nothing wrong.
PAGE = r"""---
description: "Čech's \"loop\" spaces and C*-algebras."
---

(sec-a)=
# Loops in $\ell^1$

A loop, by {prf:ref}`thm-a`(2), {eq}`eq-a`, [the page on $X$](#sec-b), and
[another](https://modernmath.com/a_{b}/): C\*-algebras, at a cost of \$5 or `\label{x}`, in [0,1].

:::{prf:theorem} Weak\* limits of $x_{n}$
:label: thm-a

1. The limit is
   $$
   \lim_{n}\begin{pmatrix}1&2\end{pmatrix}
   +x.
   $$
2. A display with a label:

   $$
   \begin{pmatrix}1&2\end{pmatrix}
   = y
   $$ (eq-a)
:::

:::{prf:proof}
Then
\begin{equation*}
\int_{X}f\,d\mu=0\qquad\text{for all $f$}.
\end{equation*}
Indeed, $$f=0$$ and
$$
\begin{aligned}
f&=\{0\}\\
&=\$
\end{aligned}
$$
hold.
:::

:::{figure} ../../figures/a_{b}.svg
:name: fig-a
:alt: A loop in X

A loop in $X_{0}$.
:::

| Space | Dual |
|---|---|
| $c_{0}$ | $\ell^1$ |

% a comment with \ref{x} and one $
```
\label{code}
```

% history

Čech defined it {cite:p}`Cech1932`.
"""


def kinds(text):
    return [kind for _, kind, _, _ in check_myst.faults(text)]


class Faults(unittest.TestCase):
    def assertFault(self, kind, text, line=None, count=1):
        """text has count faults of a kind and no others, the first of them on a line."""
        found = check_myst.faults(text)
        self.assertEqual([f[1] for f in found], [kind] * count, (text, found))
        if line:
            self.assertEqual(found[0][0], line, found)

    def test_a_page_without_faults(self):
        self.assertEqual(check_myst.faults(PAGE), [])

    def test_every_fault_is_found_wherever_the_text_of_the_page_stands(self):
        for place in ("A loop, by", "Weak\\* limits", "The limit is", "Indeed,", "$X_{0}$", "| Space",
                      "Čech defined", "# Loops", "[the page", ":alt: A loop", "Čech's"):
            with self.subTest(place=place):
                self.assertEqual(PAGE.count(place), 1)
                line = PAGE[:PAGE.index(place)].count("\n") + 1
                self.assertFault("accent", PAGE.replace(place, place + r" \v{C}ech"), line)

    def test_references_and_citations(self):
        for command in (r"\ref{thm:a}", r"\eqref{eq:a}", r"\cref{thm:a}", r"\Cref{thm:a}", r"\label{sec:a}",
                        r"\cite{Key}", r"\citep{Key}", r"\citet[p.~2]{Key}", r"\autoref{thm:a}"):
            with self.subTest(command=command):
                self.assertFault("reference", f"The space $X$\nis compact by {command}.", 2)

    def test_accents_and_letters(self):
        for word in (r"Fr\'echet", r"G\"odel", r"\v{C}ech", r"Dubinski\u{\i}", r"Dubinski\u\i", r"Gon\c{c}alves",
                     r"Erd\H{o}s", r"Erd\H os", r"Lindel\"{o}f", r"Fr\'{e}chet", r"\=a", r"\~n", r"H\^opital",
                     r"\.Zuk", r"S\o rensen", r"S{\o}rensen", r"\L ojasiewicz", r"Pawe\l", r"\ss", r"\AA rhus"):
            with self.subTest(word=word):
                self.assertFault("accent", f"The space of {word} is compact.", 1)

    def test_two_accents_of_a_word_are_two_faults(self):
        self.assertFault("accent", r"by Fr\'ed\'eric", 1, count=2)

    def test_displays_in_brackets(self):
        self.assertFault("display", "We have\n\\[\nx=y\n\\]\nand more.", 2, count=2)
        self.assertFault("display", r"We have \(x=y\).", 1, count=2)

    def test_a_matrix_after_a_line_of_text_cuts_the_display(self):
        for environment in ("pmatrix", "bmatrix", "matrix", "align*", "gather"):
            with self.subTest(environment=environment):
                display = f"$$\n\\begin{{{environment}}}\n1&2\n\\end{{{environment}}}\n$$\n"
                self.assertFault("formula", f"We put\n{display}for $x$ in $X$.", 2)
                self.assertEqual(kinds(f"We put\n\n{display}\nfor $x$ in $X$."), [])
                named = display.replace("\n\\begin", "\nA=\\begin")
                self.assertEqual(kinds(f"We put\n{named}for $x$ in $X$."), [])

    def test_a_matrix_at_the_start_of_a_later_line(self):
        """As on the page on eigenvalues in #457: \\begin{aligned} does not protect the matrix."""
        display = "$$\n\\begin{aligned}\n\\begin{pmatrix}1\\end{pmatrix}&=1.\n\\end{aligned}\n$$"
        found = check_myst.faults(f"Over $R$ we have\n{display}\nLet $d$ be it.")
        self.assertEqual(found[0][:2], (2, "formula"))
        self.assertEqual(kinds(f"Over $R$ we have\n\n{display}\nLet $d$ be it."), [])

    def test_the_line_that_cuts_the_display_is_named(self):
        (_, _, _, advice), = check_myst.faults("We put\n$$\n\\begin{pmatrix}1\\end{pmatrix}\n$$\nfor $x$.")
        self.assertIn("reads line 3 as a formula of its own", advice)

    def test_other_lines_that_cut_a_formula_after_text(self):
        for line, name in (("- b", "an item of a list"), ("+ b", "an item of a list"),
                           ("=", "the underline of a heading"), ("> b", "a quotation"), ("# b", "a heading"), ("% b", "a comment")):
            with self.subTest(line=line):
                (at, kind, _, advice), = check_myst.faults(f"We put\n$$\na\n{line}\nc\n$$")
                self.assertEqual((at, kind), (2, "formula"))
                self.assertIn(f"line 4 as {name}", advice)
                self.assertEqual(kinds(f"We put\n\n$$\na\n{line}\nc\n$$"), [])
        self.assertEqual(kinds("We put\n$$\na\n-b\n=c\n    - d\n$$\nhere."), [])   # these open nothing

    def test_formulas_without_a_partner(self):
        self.assertFault("formula", "The space $X is compact.\n\nThe space $Y$ too.", 1)
        self.assertFault("formula", "$$\nx\n\ny\n", 1)
        self.assertFault("formula", "The bound 2^{-N} holds.", 1)
        self.assertFault("formula", "The sequence x_{n} converges.", 1)

    def test_the_label_of_a_display_after_text(self):
        self.assertFault("label", "We put\n$$\nx=y\n$$ (eq-a)\nhere.", 4)
        self.assertEqual(kinds("We put\n\n$$\nx=y\n$$ (eq-a)\n\nhere."), [])
        self.assertEqual(kinds("We put\n$$\nx=y\n$$ (compare the well-known case)"), [])

    def test_other_commands(self):
        for text in (r"an \emph{open} set", r"see \S 2", r"a set\, of points", r"\begin{itemize}", r"a \\emph{b}",
                     r"\textup{(2)}", r"semi\-group"):
            with self.subTest(text=text):
                self.assertEqual(len(kinds(text)), 1)

    def test_text_that_mystmd_shows_as_code_or_plain(self):
        self.assertFault("formula", "We put\n\n    $$\n    x\n    $$\n", 3)
        self.assertFault("formula", ":::{prf:remark}\nA\n:::\n:::\n\nThe space $X$.", 6)
        self.assertFault("formula", '---\ndescription: "The space $X$."\n---\n\nThe space $X$.', 2)
        self.assertFault("formula", ":::{figure} a.svg\n:alt: The space $X$\n\nThe space $X$.\n:::", 2)

    def test_what_is_not_text(self):
        for text in (r"``\ref{a} ` $``", "```{code-block} latex\n\\ref{a}\n```", "{math}`x_{1}`", "<!-- \\ref{a} -->",
                     "```{math}\n\\ref{a}\n```", "[a](https://x.org/a_{b})", r"\*, \_, \#, \{x\}, and \$",
                     "\\begin{equation*}\nx\n\\end{equation*}"):
            with self.subTest(text=text):
                self.assertEqual(kinds(text), [])


# A statement of a LaTeX file whose conclusion follows a list, and its MyST version.
SOURCE = r"""\begin{theorem}[A limit]
\label{thm:a}
\uses{def:b}
Let $f$ satisfy the following two conditions. % a comment
\begin{enumerate}[label=(\alph*)]
\item The map $f$ is continuous.
\item The bound of Theorem~\ref{thm:b} holds for every $x$, that is,
\[
f(x)\le1 .
\]
\end{enumerate}
Then for every $x$ there is a limit of the \emph{iterates} of $f$.
\end{theorem}
"""
TWIN = r""":::{prf:theorem} A limit
:label: thm-a

Let $f$ satisfy the following two conditions.

1. The map $f$ is continuous.
1. The bound of {prf:ref}`thm-b` holds for every $x$, that is,
   $$
   f(x)\le1 .
   $$

Then for every $x$ there is a limit of the *iterates* of $f$.
:::
"""


class Lists(unittest.TestCase):
    def lists(self, page, source=SOURCE):
        """The lines and the first two words of the texts in the last item of a list, and how many texts are missing."""
        found, missing = check_myst.in_lists(page, source)
        self.assertTrue(all(kind == "list" for _, kind, _, _ in found))
        return [(line, " ".join(words.split()[:2])) for line, _, words, _ in found], len(missing)

    def test_text_after_a_blank_line_is_outside_the_list(self):
        self.assertEqual(self.lists(TWIN), ([], 0))

    def test_text_straight_after_the_list_is_in_its_last_item(self):
        self.assertEqual(self.lists(TWIN.replace("   $$\n\nThen", "   $$\nThen")), ([(11, "then for")], 0))
        source = SOURCE.replace(", that is,\n\\[\nf(x)\\le1 .\n\\]", ".")
        page = TWIN.replace(", that is,\n   $$\n   f(x)\\le1 .\n   $$\n", ".\n")
        self.assertEqual(self.lists(page, source), ([], 0))
        for between in ("\n", " ", ""):
            with self.subTest(between=between):
                self.assertEqual(self.lists(page.replace("$x$.\n\nThen", f"$x$.{between}Then"), source),
                                 ([(7 + len(between.strip(" ")), "then for")], 0))

    def test_indented_text_after_a_blank_line_is_in_the_last_item(self):
        self.assertEqual(self.lists(TWIN.replace("\nThen", "\n   Then")), ([(12, "then for")], 0))

    def test_text_after_a_list_inside_an_item(self):
        source = (r"\begin{itemize}\item One of these two holds: \begin{enumerate}\item the first;\item the second."
                  r"\end{enumerate} In both cases the claim follows. \item Nothing else.\end{itemize}")
        page = "- One of these two holds:\n  1. the first;\n  2. the second.\n\n  In both cases the claim follows.\n- Nothing else.\n"
        self.assertEqual(self.lists(page, source), ([], 0))
        self.assertEqual(self.lists(page.replace("\n\n  In", "\n  In"), source), ([(4, "in both")], 0))

    def test_only_text_that_follows_a_list_is_compared(self):
        for end in (r"\end{theorem} Then for every point there is a limit.", r"\end{enumerate}\begin{proof} Then all is clear here.",
                    r"\begin{itemize}\item Then for every point there is a limit.\end{itemize}", "% Then for every point"):
            with self.subTest(end=end):
                self.assertEqual(check_myst.after_lists(r"\begin{enumerate}\item A map.\end{enumerate}" + end), [])

    def test_text_that_is_not_on_the_page(self):
        self.assertEqual(self.lists(TWIN.replace("Then for every $x$ there is a", "Hence there is always some")), ([], 1))
        self.assertEqual(self.lists(TWIN.replace("there is a limit", "there exists a limit")), ([], 0))


class Command(unittest.TestCase):
    def run_on(self, sources=(), **pages):
        """What the script prints for pages of these texts, and whether it fails."""
        with tempfile.TemporaryDirectory() as folder:
            area, latex = (Path(folder) / version / "54-general-topology" for version in ("myst", "latex"))
            area.mkdir(parents=True)
            latex.mkdir(parents=True)
            for name, text in pages.items():
                (area / f"{name}.md").write_text(text, encoding="utf-8")
            for name, text in dict(sources).items():
                (latex / f"{name}.tex").write_text(text, encoding="utf-8")
            out = io.StringIO()
            with (mock.patch.object(check_myst, "MYST", area.parent), mock.patch.object(check_myst, "LATEX", latex.parent),
                  contextlib.redirect_stdout(out)):
                try:
                    check_myst.main([])
                except SystemExit as stop:
                    return out.getvalue(), stop.code
            return out.getvalue(), None

    def test_it_names_the_page_and_the_line_and_fails(self):
        out, code = self.run_on(a=PAGE, b="A space\nof \\v{C}ech.\n")
        self.assertIn("myst/54-general-topology/b.md:2: accent: …A space of \\v{C}ech.…", out)
        self.assertEqual(out.count("\n"), 1)
        self.assertIn("1 accent", code)

    def test_it_passes(self):
        said = "No LaTeX outside formulas, and no text drawn into a list, on the 1 MyST pages\n"
        self.assertEqual(self.run_on(a=PAGE), (said, None))
        self.assertEqual(self.run_on({"a": SOURCE}, a=TWIN), (said, None))

    def test_it_compares_a_page_with_its_latex_version(self):
        joined = TWIN.replace("   $$\n\nThen", "   $$\nThen")
        for page, source in ("a", "a"), ("index", "00-about"):
            with self.subTest(page=page):
                out, code = self.run_on({source: SOURCE}, **{page: joined})
                self.assertIn(f"myst/54-general-topology/{page}.md:11: list: …then for every there is a limit of…", out)
                self.assertIn("1 list", code)

    def test_a_text_that_is_not_on_the_page_is_named_but_does_not_fail(self):
        out, code = self.run_on({"a": SOURCE}, a=TWIN.replace("Then for every $x$ there is a", "Hence there is always some"))
        self.assertIn("myst/54-general-topology/a.md: not compared: ", out)
        self.assertIsNone(code)

    def test_the_build_runs_it_before_the_site_is_built(self):
        steps = (ROOT / ".github" / "workflows" / "build.yml").read_text(encoding="utf-8")
        self.assertIn("run: python3 latex/tools/check_myst.py\n", steps)
        self.assertLess(steps.index("latex/tools/check_myst.py"), steps.index("Build MyST version"))


if __name__ == "__main__":
    unittest.main()
