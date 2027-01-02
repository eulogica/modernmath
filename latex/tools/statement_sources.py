#!/usr/bin/env python3
"""The sources of the statements: where the literature has each definition and each result.

The box under a statement ("Dependencies, links, and sources") names, on both sites and on the
tag page of the statement, the places in the literature that the LaTeX source gives in these
lines, which print nothing where they stand (AGENTS.md, "People, works and links", rule 4):

  \\earliest{...}         the earliest source found, in the row "Sources", before the others;
  \\origin{...}           where the statement is from, in the row "Sources";
  \\othername{...}        where the same notion or result has another name;
  \\othermeaning{...}     where the same name means something else;
  \\otherhypotheses{...}  where the result is stated under other hypotheses;
  \\flawed{...}           where its proof has a gap or a mistake.

A line holds citations with their places, \\cite[Theorem~2.1]{Key}, with a few words after them
where they help, and "; " between two of them. The last four need the words: which name, which
meaning, which hypotheses, what is wrong. \\source{...}, what the statement relies on, is not
shown: the proof tree shows it.

rows() reads the lines of a statement, and myst(), html_text() and markdown() write a row for the
MyST site, the LaTeX site and the copies for programs. faults() is the check of the lines that
house_style.py makes. Nothing here is written by hand on a page.

Usage: python3 latex/tools/statement_sources.py [ENTRY or AREA ...]
Without arguments: how many statements of each area have sources, have only a \\source line, which
may say where the statement is from and then belongs in \\origin, or have none. With the name of a
page or of an area, such as 54-general-topology/19-t0-t1-spaces, also the labels of the last two
kinds, and those of the definitions and named theorems without an \\earliest line.
"""
import collections
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402
import site_map  # noqa: E402

# The row of the box in which each line stands, in the order of the rows.
ROWS = {"earliest": "Sources", "origin": "Sources", "othername": "Other names",
        "othermeaning": "Other meanings of the name", "otherhypotheses": "Other hypotheses",
        "flawed": "Flawed or incomplete proofs"}
EARLIEST = " (earliest source found)"
NEEDS_WORDS = {"othername": "the other name", "othermeaning": "the other meaning",
               "otherhypotheses": "the hypotheses", "flawed": "what is wrong with the proof"}
NOT_IN_DEFINITIONS = ("otherhypotheses", "flawed")   # a definition has no hypotheses and no proof
OURS = "noted by ModernMath"   # in \flawed, of a gap that no work reports
# A work that was not read, before the one that reports it, belongs in the History (AGENTS.md,
# "Sources of the statements", rule 3). \flawed may have the words: it names who reports the fault.
REPORTED = re.compile(r"\baccording[\s~]+to\b", re.I)
KINDS = ("definition",) + site_map.RESULTS + ("lemma",)   # those that the report counts

CITE = re.compile(r"\\cite(?:\[((?:[^\[\]]|\[[^\]]*\])*)\])?\{([^}]*)\}")
MATHS = re.compile(r"(?<!\\)\$((?:\\.|[^$\\])+)\$|\\\((.+?)\\\)", re.S)
# What may stand in the words of a line, besides formulas: a section sign, accents, letters
# and emphasis. What both sites would have to write in their own way may not.
COMMAND = re.compile(r"\\[A-Za-z]+")
KNOWN = {"\\" + c for c in ("S", "emph", "textit", "c", "v", "u", "H", "r", *site_map.LETTERS)}
MARKDOWN = re.compile(r"([\\`*_\[\]{}<>$|~^])")
QUOTES = re.compile(r"``(.+?)''", re.S)      # a pair: the primes of Theorem 3.2'' stay as they are
DEGREE = re.compile(r"\^\s*(?:\{\s*\\circ\s*\}|\\circ(?![A-Za-z]))")   # of a place such as $1^\circ$


# ------------------------------------------------------------------ reading
def lines(text):
    """The lines of literature in the source text of a statement: [(command, what it holds)]."""
    return [(m.group(1), " ".join(site_map.balanced(text, m.end())[0].split()).rstrip(";. "))
            for m in site_map.LITERATURE.finditer(text)]


def pieces(tex):
    """What a line holds, in order: ("cite", key, place), ("maths", tex) or ("words", text)."""
    out, at = [], 0

    def words(part):
        start = 0
        for m in MATHS.finditer(part):
            plain(part[start:m.start()])
            out.append(("maths", (m.group(1) or m.group(2)).strip()))
            start = m.end()
        plain(part[start:])

    def plain(part):
        if part:   # site_map.plain() trims its text: the bars keep the spaces and the commas
            s = re.sub(r"\\S(?![A-Za-z])[\s~]*", "§", part)
            out.append(("words", site_map.plain(f"|{s}|")[1:-1]))

    tex = QUOTES.sub(r"“\1”", tex)
    for m in CITE.finditer(tex):
        words(tex[at:m.start()])
        for i, key in enumerate(k.strip() for k in m.group(2).split(",") if k.strip()):
            if i:
                out.append(("words", ", "))
            out.append(("cite", key, site_map.locator(DEGREE.sub("°", m.group(1) or ""))))
        at = m.end()
    words(tex[at:])
    return out


def rows(text):
    """The rows on the sources of a statement, from its source text: [(title, pieces)]."""
    found = {}
    given = lines(text)
    for command, title in ROWS.items():
        for name, tex in given:
            if name == command and tex:
                row = found.setdefault(title, [])
                if row:
                    row.append(("words", "; "))
                row += pieces(tex)
                if command == "earliest":
                    row.append(("words", EARLIEST))
    return list(found.items())


def items(tex):
    """The parts of a line: what stands between two semicolons outside formulas and brackets."""
    out, depth, maths, start = [], 0, False, 0
    for i, c in enumerate(tex):
        if tex[i - 1:i] == "\\":
            continue
        maths ^= c == "$"
        if not maths:
            depth += (c in "([{") - (c in ")]}")
        if c == ";" and not maths and depth <= 0:
            out.append(tex[start:i])
            start = i + 1
    return [x.strip() for x in out + [tex[start:]] if x.strip()]


# ------------------------------------------------------------------ writing
def author_year(fields):
    """A work as mystmd names it in a sentence: "Ellis (1960)", "Irwin & Solecki (2006)",
    "Hart et al. (2004)". fields: those of its entry in the bibliography."""
    who = []
    for one in re.split(r"\s+and\s+", " ".join((fields.get("author") or fields.get("editor") or "").split())):
        if one.startswith("{") and one.endswith("}") or "," not in one and " " not in one:
            who.append(site_map.plain(one))
        elif one:
            who.append(site_map.plain(one.split(",")[0] if "," in one else one.split(" ")[-1]))
    if len(who) > 2 or "others" in who[1:]:
        said = f"{who[0]} et al."
    else:
        said = " & ".join(who) or site_map.plain(fields.get("title", ""))
    year = fields.get("year") or fields.get("date", "")[:4]
    return f"{said} ({site_map.plain(year)})" if year else said


def myst(row):
    """A row for a MyST page. A citation is a role, so that mystmd puts the work into the
    Bibliography of the page."""
    out = []
    for kind, first, *place in row:
        if kind == "cite":
            out.append(f"{{cite:t}}`{first}`" + (", " + MARKDOWN.sub(r"\\\1", place[0]) if place[0] else ""))
        else:
            out.append(f"${first}$" if kind == "maths" else MARKDOWN.sub(r"\\\1", first))
    return "".join(out)


def markdown(row):
    """A row for the copies for programs, which name a work by its key."""
    return "".join(f"[{p[1]}]" + (f", {p[2]}" if p[2] else "") if p[0] == "cite" else
                   f"${p[1]}$" if p[0] == "maths" else p[1] for p in row)


def html_text(row, link):
    """A row for a page of the LaTeX site; link(key) names a work, with a link to it. As in the
    rest of the page, MathJax writes the formulas."""
    return "".join(link(p[1]) + (f", {html.escape(p[2])}" if p[2] else "") if p[0] == "cite" else
                   f"\\({html.escape(p[1], quote=False)}\\)" if p[0] == "maths" else html.escape(p[1])
                   for p in row)


# ------------------------------------------------------------------ checking
def faults(kind, text, known):
    """What is wrong with the lines of literature of a statement, or of a proof (kind "proof");
    known holds the keys of the bibliography."""
    out, places = [], collections.defaultdict(set)
    for command, tex in lines(text):
        name = "\\" + command
        if kind == "proof" and command != "source":
            out.append(f"{name} stands in a proof: it belongs in the statement")
        if kind == "definition" and command in NOT_IN_DEFINITIONS:
            out.append(f"{name} in a definition")
        if not tex:
            out.append(f"{name} is empty")
        if command != "flawed" and REPORTED.search(tex):
            out.append(f"{name}: \"according to\": a work known only from another one is no source "
                       "here, report it in the History")
        for key in site_map.cite_keys(tex):
            if key not in known:
                out.append(f"{name}: {key} is not in the bibliography")
        if command == "source":
            continue
        bare = MATHS.sub(" ", CITE.sub(" ", tex))
        for c in sorted(set(COMMAND.findall(bare)) - KNOWN):
            out.append(f"{name}: {c} outside a formula")
        if "$" in bare.replace("\\$", ""):
            out.append(f"{name}: a formula does not end")
        for at, part in enumerate(items(tex)):
            cites = [(p[1], p[2]) for p in pieces(part) if p[0] == "cite"]
            said = re.findall(r"[^\W\d_]{2,}", CITE.sub(" ", part))
            short = " ".join(part.split())[:60]
            if not cites:   # after a work, a remark on those before it: "both for finite groups"
                if not at or re.match(r"ibid", part, re.I):
                    out.append(f"{name}: no work in \"{short}\"")
                continue
            if command == "earliest" and not any(place for _, place in cites):
                out.append(f"{name}: no place in {cites[0][0]}")
            if command in NEEDS_WORDS and not said:
                out.append(f"{name}: say {NEEDS_WORDS[command]} in {cites[0][0]}")
            if command == "flawed" and said and len(cites) < 2 and OURS not in part:
                out.append(f"{name}: no work that reports the fault in {cites[0][0]}")
            if command in ("earliest", "origin"):
                places[command].update(cites)
    for key, place in sorted(places["earliest"] & places["origin"]):
        out.append(f"{key}, {place} stands in \\earliest and in \\origin: leave it in \\earliest")
    return out


def main(argv):
    if sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    src = site_map.read(layout.LATEX)
    areas = {layout.part_of(s) for s in layout.stems() if s != layout.FRONT}
    lost = [a for a in argv if a not in areas and a not in layout.stems()]
    if lost:
        sys.exit("no such page or area: " + ", ".join(lost))
    count, listed = collections.defaultdict(collections.Counter), collections.defaultdict(list)
    for s in src["statements"]:
        if s["kind"] not in KINDS:
            continue
        area, given = layout.part_of(s["file"]), {c for c, _ in lines(s["text"])}
        kind = "sources" if given & {"earliest", "origin"} else "source" if "source" in given else "none"
        early = "earliest" in given
        count[area].update([kind, "all"] + ["earliest"] * early)
        if area in argv or s["file"] in argv:
            if kind != "sources":
                listed["only \\source" if kind == "source" else "no source"].append(s)
            if not early and (s["kind"] == "definition" or s["kind"] == "theorem" and s["title"]):
                listed["no \\earliest"].append(s)
    total = sum(count.values(), collections.Counter())
    print(f"{'':34}{'all':>8}{'sources':>9}{'earliest':>10}{'only \\source':>14}{'none':>7}")
    for area, c in [*sorted(count.items()), ("all areas", total)]:
        print(f"{area[:33]:34}{c['all']:8}{c['sources']:9}{c['earliest']:10}{c['source']:14}{c['none']:7}")
    for what, found in listed.items():
        print(f"\n{what} ({len(found)}):")
        for s in found:
            print(f"  {s['label']}  {s['kind']} {s['num']}" + (f", {s['title']}" if s["title"] else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
