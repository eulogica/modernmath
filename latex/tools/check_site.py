#!/usr/bin/env python3
"""Fail if raw TeX or an unresolved reference shows anywhere on the built site.

Readers should never see TeX source. Maths is typeset by KaTeX on the MyST site (its
longest pages hold MathML, see myst/tools/light_pages.py) and by MathJax on the LaTeX site, and the places that show text as it is (browser-tab
titles, tooltips, labels for screen readers) carry Unicode instead (see untex in
site_map.py). This check reads every page of the built site, both versions and the
proof trees, and lists any TeX left where readers see it:

  * the browser-tab title, the page description, and the title, aria-label and alt
    attributes;
  * the text, outside typeset maths, code and scripts. On the pages that use
    MathJax (the LaTeX site and the proof trees) the maths is still TeX in the HTML,
    between \\( \\) or in displayed environments, until MathJax typesets it in the
    browser, so that is left out too.

It catches, for instance, maths in a MyST page title, a stray \\label left in a
MyST file, a bibliography entry whose maths the citation renderer prints as TeX, or an
accent written as a command (\\v{C}ech). check_myst.py finds most of this in the MyST files
before the build, and also what the site no longer shows as TeX: Markdown drops the
backslashes of Fr\\'ed\\'eric.

On the pages that use MathJax it also reads the formulas, since a formula that MathJax cannot
typeset shows only in the browser. It lists each environment that MathJax does not know (an error
message takes the place of the whole formula), each command that it does not know (its name shows
in red), and each command inside \\text{...}, which shows as it is written. The names that it knows
are in mathjax_names.py; postprocess.py mends what plasTeX is known to write.

It also lists each "??" in the text, which plasTeX writes for a \\ref to a label that does
not exist or whose heading has no number.

Usage: python3 latex/tools/check_site.py SITE    (the folder the workflow publishes)
"""
import gc
import os
from itertools import groupby
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from bs4 import BeautifulSoup, Comment

from mathjax_names import COMMANDS, ENVIRONMENTS

# A command (\label, \mathbb), \( \) or \[ \], $...$, a braced sub- or superscript, an accent
# (\'e, \v{C}, \u{\i}), or a letter written as a command (\o, \l).
TEX = re.compile(r"\\[A-Za-z]{2,}|\\[()\[\]]|\$(?!\s)[^$]+?(?<!\s)\$|[_^]\{|"
                 r"\\['`\"^~=.]\{?\\?[A-Za-z]|\\[uvHtcdbkr]\s?(?:\{|\\[ij](?![A-Za-z]))|\\[oOlLij](?![A-Za-z])")
# What plasTeX writes for a reference that it cannot resolve.
UNRESOLVED = re.compile(r"\?\?")
# Maths that MathJax typesets on the LaTeX site.
MATHJAX = re.compile(r"\\\(.*?\\\)|\\\[.*?\\\]|\$\$.*?\$\$|"
                     r"\\begin\{([a-z]+\*?)\}.*?\\end\{\1\}", re.S)
# The parts of a formula to check: a line break or another command of one character, a command
# with a name, and the argument of a command that sets text.
COMMAND = re.compile(r"\\([A-Za-z]+|.)", re.S)
ENVIRONMENT = re.compile(r"\\begin\s*\{([^{}]*)\}")
TEXT_ARGUMENT = re.compile(r"\\(?:text(?:rm|it|bf|sf|tt|up|normal)?|[mhf]box)\s*"
                           r"\{((?:[^{}]|\{[^{}]*\})*)\}")
MATHS_IN_TEXT = re.compile(r"\$[^$]*\$|\\\(.*?\\\)", re.S)
NOT_FORMULA = {"script", "style", "code", "pre", "textarea", "math", "mjx-container"}
NOT_TEXT = "head, script, style, code, pre, textarea, .katex, math, mjx-container, .displaymath"
ATTRIBUTES = ("title", "aria-label", "alt")
LONGEST = 40  # problems listed in full; the rest are counted


def named(tex):
    """The commands with a name in a piece of TeX, without their backslash."""
    return [c for c in COMMAND.findall(tex) if c.isascii() and c.isalpha()]


def formula_problems(formula):
    """What MathJax cannot typeset in a formula, one line for each kind."""
    found = []
    environments = {e for e in ENVIRONMENT.findall(formula) if e not in ENVIRONMENTS}
    commands = {c for c in named(formula) if c not in COMMANDS}
    in_text = {c for argument in TEXT_ARGUMENT.findall(formula)
               for c in named(MATHS_IN_TEXT.sub(" ", argument)) if c not in ("ref", "eqref")}
    found += [f"MathJax does not know the environment {e}" for e in sorted(environments)]
    found += [f"MathJax does not know \\{c}" for c in sorted(commands)]
    found += [f"MathJax shows \\{c} inside \\text{{...}} as it is written"
              for c in sorted(in_text - commands)]
    return [f"formula: {what}: …{' '.join(formula.split())[:100]}…" for what in found]


def problems(path):
    html = path.read_text(encoding="utf-8", errors="replace")
    mathjax = "mathjax" in html.lower()
    soup = BeautifulSoup(html, "html.parser")
    found = []
    shown = []
    if soup.title and soup.title.string:
        shown.append(("tab title", soup.title.string))
    for meta in soup.find_all("meta", content=True):
        if re.search(r"title|description", meta.get("name", "") + meta.get("property", "")):
            shown.append((meta.get("name") or meta.get("property"), meta["content"]))
    for el in soup.find_all(True):
        for attr in ATTRIBUTES:
            if isinstance(el.get(attr), str):
                shown.append((f"{attr} of <{el.name}>", el[attr]))
    for where, value in shown:
        if TEX.search(value):
            found.append(f"{where}: {value.strip()[:100]}")
    for node in soup.find_all(string=lambda s: "\\" in s) if mathjax else ():
        if not isinstance(node, Comment) and not any(
                p.name in NOT_FORMULA or "katex" in (p.get("class") or ()) for p in node.parents):
            for m in MATHJAX.finditer(node):
                found += formula_problems(m.group(0))
    for el in soup.select(NOT_TEXT):
        el.decompose()
    for node in soup.find_all(string=True):
        text = MATHJAX.sub(" ", str(node)) if mathjax else str(node)
        for what, pattern in (("text", TEX), ("unresolved reference", UNRESOLVED)):
            m = pattern.search(text)
            if m:
                found.append(f"{what}: …" + text[max(0, m.start() - 50):m.end() + 40].strip()
                             .replace("\n", " ") + "…")
    return found


# Beautiful Soup trees contain cycles. Collect after a few MiB of input
# instead of retaining several large documents in every worker.
uncollected_bytes = 0


def checked(path):
    global uncollected_bytes
    found = problems(path)
    uncollected_bytes += path.stat().st_size
    if uncollected_bytes >= 4 * 1024 * 1024:
        gc.collect()
        uncollected_bytes = 0
    return found


def large(path):
    return path.stat().st_size > 4 * 1024 * 1024


def reports(pages, workers):
    """Preserve order. Drain and release the pool before oversized pages."""
    if workers == 1 or len(pages) < 32:
        yield from map(problems, pages)
        return
    for oversized, group in groupby(pages, large):
        batch = list(group)
        # A single fresh worker for a large run also releases its high-water
        # allocation before ordinary pages resume.
        with ProcessPoolExecutor(max_workers=1 if oversized else workers) as pool:
            for start in range(0, len(batch), 512):
                yield from pool.map(checked, batch[start:start + 512], chunksize=4)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    site = Path(sys.argv[1])
    pages = sorted(site.rglob("*.html"))
    report = []
    cpus = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count()
    workers = min(2, cpus or 1)
    if "MM_SITE_WORKERS" in os.environ:
        value = os.environ["MM_SITE_WORKERS"]
        if value not in ("1", "2", "3"):
            sys.exit("MM_SITE_WORKERS must be 1, 2 or 3")
        workers = min(cpus or 1, int(value))
    for path, findings in zip(pages, reports(pages, workers), strict=True):
        rel = path.relative_to(site)
        for problem in findings:
            report.append(f"{rel}: {problem}")
    if report:
        print("Raw TeX, formulas that MathJax cannot typeset, or unresolved references on "
              f"{len({r.split(':')[0] for r in report})} of {len(pages)} pages:")
        for line in report[:LONGEST]:
            print("  " + line)
        if len(report) > LONGEST:
            print(f"  … and {len(report) - LONGEST} more")
        print("Write maths in titles and references.bib as TeX; see AGENTS.md for where "
              "the build turns it into Unicode. An unresolved reference is a \\ref to a label "
              "that does not exist or whose heading has no number (--sec-num-depth in "
              "latex/build.sh). If plasTeX changed a formula that is right in the source, mend it in "
              "mend_formulas of latex/tools/postprocess.py; otherwise write it with commands that "
              "MathJax knows.")
        sys.exit(1)
    print("No raw TeX, no formula that MathJax cannot typeset, and no unresolved reference on the "
          f"{len(pages)} pages of {site}")


if __name__ == "__main__":
    main()
