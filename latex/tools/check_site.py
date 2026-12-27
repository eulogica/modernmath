#!/usr/bin/env python3
"""Fail if raw TeX or an unresolved reference shows anywhere on the built site, or if a page
loads something from another host.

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

A page that loads a script, a style sheet, a font, a picture or a frame from another host tells
that host the network address of its reader, which the privacy notice (privacy.html) says that no
page does. This check lists the files that the markup and the style sheets of a page load from
elsewhere; libraries.py says how to serve one from here. It does not run the scripts of a page.

Usage: python3 latex/tools/check_site.py SITE    (the folder the workflow publishes)
"""
import re
import sys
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
# What a page loads by itself: the elements and their attribute. A link loads only with some
# relations: a canonical address, for instance, is not fetched.
LOADS = {"script": ("src",), "img": ("src", "srcset"), "source": ("src", "srcset"), "iframe": ("src",), "embed": ("src",),
         "object": ("data",), "video": ("src", "poster"), "audio": ("src",), "track": ("src",), "link": ("href",), "image": ("href", "xlink:href")}
LINKS = {"stylesheet", "preload", "modulepreload", "prefetch", "preconnect", "dns-prefetch", "icon", "apple-touch-icon", "manifest"}
ELSEWHERE = re.compile(r"(?:https?:)?//(?!(?:www\.)?modernmath\.com(?:[/:?#]|$))[^\s,\"')]+", re.I)
IN_STYLE = re.compile(r"(?:url\(|@import)\s*[\"']?((?:https?:)?//[^\s\"')]+)", re.I)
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


def outside_loads(soup):
    """The files that a page loads from another host, one line for each."""
    found = []
    for el in soup.find_all(list(LOADS)):
        if el.name == "link" and not LINKS & {r.lower() for r in el.get("rel", [])}:
            continue
        for attribute in LOADS[el.name]:
            value = (el.get(attribute) or "").strip()
            addresses = [part.split()[0] for part in value.split(",") if part.split()] if attribute == "srcset" else [value]
            found += [a for a in addresses if ELSEWHERE.match(a)]
    styles = [el.string or "" for el in soup.find_all("style")] + [el["style"] for el in soup.find_all(style=True)]
    found += [a for style in styles for a in IN_STYLE.findall(style) if ELSEWHERE.match(a)]
    return [f"loaded from another host: {a}" for a in dict.fromkeys(found)]


def problems(path):
    html = path.read_text(encoding="utf-8", errors="replace")
    mathjax = "mathjax" in html.lower()
    soup = BeautifulSoup(html, "html.parser")
    found = outside_loads(soup)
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


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    site = Path(sys.argv[1])
    pages = sorted(site.rglob("*.html"))
    report = []
    for path in pages:
        rel = path.relative_to(site)
        for problem in problems(path):
            report.append(f"{rel}: {problem}")
    if report:
        print("Raw TeX, formulas that MathJax cannot typeset, unresolved references, or files loaded from another host on "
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
              "MathJax knows. Serve what a page loads from this site: latex/tools/libraries.py.")
        sys.exit(1)
    print("No raw TeX, no formula that MathJax cannot typeset, no unresolved reference, and nothing loaded from another host on the "
          f"{len(pages)} pages of {site}")


if __name__ == "__main__":
    main()
