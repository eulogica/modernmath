#!/usr/bin/env python3
"""The search of ModernMath: one index and one search box for every part of the site.

Writes SITE/search/: index-v2.json, the index; text-<id>.json, the text of the statements
and proofs, named by its id; search.js (next to this file), the search box that every view
loads; and index.html (template: search.html, next to this file), the search page, at
/search/?q=... The index is read from the LaTeX sources with
site_map.read(), as the map on the front page, the proof trees, the dependency graphs and
the atlas are, so its statements, numbers and titles are those of both sites. It holds:

  * the statements: label, kind, number, title (TeX as Unicode text, site_map.plain),
    permanent tag (latex/tags), page, flag (status.py) and whether it is a main result,
    a theorem that no other statement uses (as on the page /proof-tree/main/);
  * the pages ("entries"): label, title, area, MSC2020 codes (msc/entries.tsv), address on the
    MyST site and page of the LaTeX site, whether they are the introduction of an area, their
    tag (page_tags.py), and the other tags that lead to them, separated by spaces: the
    four-character one and those they had before;
  * the areas, with their codes, as in latex/tools/layout.py;
  * every class of MSC2020 (msc/MSC_2020.csv), with the number of pages under it.

The text file holds the text of every statement, with its label, in the order of the
statements of the index, and of every proof, with the statement it proves (plain_text():
maths keeps its letters and symbols, references their numbers, citations their locators).
search.js reads it only once a query is typed. Index and text must come from the same
build: the text's id (text_id()) is the SHA-256 of its labels, its texts and its proofs
with the statements they prove, anything that can change which statement a text belongs
to; the index names the text file by that id and gives the id and the numbers of rows;
and search.js uses a text only if it is the one its index names, with the labels of the
index in the same order, every row well formed (search.js: mismatch()), and then gives
each text to the statement with its label. A page whose index is older than the site (a
page left open across a deployment, or a copy in the browser's cache) asks for a text
that is no longer there, reads the index again and then its text; meanwhile it searches
without the text. The index has a name of its own, index-v2.json, so that the search.js
of an earlier build, which paired index.json and text.json by position alone, finds
neither file in a site written now. check() refuses to write an index and a text that
are not of the same build, or labels of more than one statement.

search.js finds what a query names: every word of the query must begin a word of the
title of a result, of its name (kind and number, tag, label, code) or, for a statement,
of its text or of the text of its proof, in that order of weight; a result found in a
text shows the words around the match. An exact tag, label or MSC2020 code comes first. Each result links to every view that shows it: its
page, its tag page, its proof tree, its place in the dependency graph of its area, in the
tree of ModernMath (/msc/) and in the atlas. Ctrl K or
Command K opens the search on every page, and so does the search button of the MyST site; the
theme's own search, of the words of the pages themselves, can be reached from there. A query
that finds nothing is tried without its small words and with its misspelt words corrected.

Usage:
  python3 latex/tools/search.py SITE      writes SITE/search/
  python3 latex/tools/search.py --check   builds the index and prints what it holds
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "msc" / "tools"))

import layout  # noqa: E402
import page_tags  # noqa: E402
import site_map  # noqa: E402

FLAG = {"certified": "c", "published": "p", "preprint": "o"}
STRONG = ("theorem", "proposition", "corollary", "lemma", "definition")
INDEX = "index-v2.json"     # the index; search.js reads it under this name
TEXT_FORMAT = 2             # the form of the text file: changes its id (text_id) too

# ------------------------------------------------------------------ the text of statements
# The text index holds the statements and proofs as plain text: what search.js matches
# words against and shows around them. Maths keeps its letters and symbols, with the
# commonest commands written in Unicode; everything that only lays out the text goes.

GREEK = {name: chr(code) for name, code in (
    ("alpha", 0x3b1), ("beta", 0x3b2), ("gamma", 0x3b3), ("delta", 0x3b4), ("epsilon", 0x3f5),
    ("varepsilon", 0x3b5), ("zeta", 0x3b6), ("eta", 0x3b7), ("theta", 0x3b8), ("vartheta", 0x3d1),
    ("iota", 0x3b9), ("kappa", 0x3ba), ("lambda", 0x3bb), ("mu", 0x3bc), ("nu", 0x3bd), ("xi", 0x3be),
    ("pi", 0x3c0), ("varpi", 0x3d6), ("rho", 0x3c1), ("varrho", 0x3f1), ("sigma", 0x3c3),
    ("varsigma", 0x3c2), ("tau", 0x3c4), ("upsilon", 0x3c5), ("phi", 0x3d5), ("varphi", 0x3c6),
    ("chi", 0x3c7), ("psi", 0x3c8), ("omega", 0x3c9), ("Gamma", 0x393), ("Delta", 0x394),
    ("Theta", 0x398), ("Lambda", 0x39b), ("Xi", 0x39e), ("Pi", 0x3a0), ("Sigma", 0x3a3),
    ("Upsilon", 0x3a5), ("Phi", 0x3a6), ("Psi", 0x3a8), ("Omega", 0x3a9))}
SYMBOL = dict(GREEK, infty="∞", ell="ℓ", aleph="ℵ", partial="∂", nabla="∇", emptyset="∅",
              varnothing="∅", notin="∉", ni="∋", to="→", rightarrow="→", longrightarrow="⟶",
              leftarrow="←", mapsto="↦", hookrightarrow="↪", twoheadrightarrow="↠", Rightarrow="⇒",
              Leftrightarrow="⇔", iff="⇔", implies="⇒", le="≤", leq="≤", ge="≥", geq="≥", ne="≠",
              neq="≠", lt="<", gt=">", subset="⊂", subseteq="⊆", supset="⊃", supseteq="⊇",
              subsetneq="⊊", cap="∩", cup="∪", bigcap="⋂", bigcup="⋃", setminus="∖", times="×",
              otimes="⊗", oplus="⊕", bigoplus="⨁", bigotimes="⨂", rtimes="⋊", ltimes="⋉", circ="∘",
              cdot="·", ast="*", star="⋆", cong="≅", simeq="≃", approx="≈", sim="∼", equiv="≡",
              prec="≺", preceq="⪯", succ="≻", perp="⊥", forall="∀", exists="∃", neg="¬", lnot="¬",
              land="∧", wedge="∧", lor="∨", vee="∨", langle="⟨", rangle="⟩", Vert="‖", vert="|",
              lVert="‖", rVert="‖", lvert="|", rvert="|", mid="|", colon=":", sum="∑", prod="∏",
              coprod="∐", int="∫", ldots="…", cdots="⋯", dots="…", vdots="⋮", ddots="⋱", prime="′",
              triangleleft="◁", trianglelefteq="⊴", lfloor="⌊", rfloor="⌋", lceil="⌈", rceil="⌉",
              uparrow="↑", downarrow="↓", restriction="↾", upharpoonright="↾", models="⊨", vdash="⊢",
              top="⊤", bot="⊥", Box="□", Diamond="◇", sqcup="⊔", bigsqcup="⨆", sqcap="⊓", cdotp="·",
              amalg="⨿", dagger="†", natural="♮", flat="♭", sharp="♯", wp="℘", Re="ℜ", Im="ℑ",
              hbar="ℏ", circledast="⊛", smallsetminus="∖", lhd="⊲", unlhd="⊴", AA="Å",
              Longleftrightarrow="⟺", Longrightarrow="⟹", Longleftarrow="⟸", longleftrightarrow="⟷",
              longmapsto="⟼", xrightarrow="→", xleftarrow="←", leftrightarrow="↔", triangle="△",
              pm="±", mp="∓", sqrt="√", lbrack="[", rbrack="]", sqsubseteq="⊑", sqsubset="⊏",
              sqsupseteq="⊒", precsim="≾", succsim="≿", lesssim="≲", gtrsim="≳", leqslant="≤",
              geqslant="≥", bigvee="⋁", bigwedge="⋀", nsubseteq="⊈", subsetneqq="⫋", vartriangle="△",
              blacktriangleleft="◂", backslash="∖", angle="∠", bullet="•", diamond="⋄", odot="⊙",
              boxtimes="⊠", divideontimes="⋇", ominus="⊖", bigodot="⨀", varinjlim="lim", varprojlim="lim",
              dashv="⊣", nearrow="↗", supsetneq="⊋", rightrightarrows="⇉", rightharpoonup="⇀",
              ddagger="‡", curvearrowright="↷", pmod="mod", bmod="mod",
              S="§", ss="ß", o="ø", O="Ø", ae="æ", oe="œ", l="ł", L="Ł", i="ı")
SYMBOL["in"] = "∈"
# Commands that only lay out maths or text: dropped.
LAYOUT = set("""left right bigl bigr Bigl Bigr biggl biggr big Big bigg Bigg middle quad qquad displaystyle
textstyle scriptstyle limits nolimits mathop mathrel mathbin mathord mathpunct nonumber notag allowbreak
noindent medskip smallskip bigskip vspace hspace hfill vfill newline linebreak par phantom hphantom
vphantom smash label tag protect relax centering item footnote enspace thinspace negthinspace
mathstrut strut displaybreak cr hline rm bf it sf tt cal not boxed substack qedhere smallfrown
jmath frac tfrac dfrac binom overset underset stackrel""".split())
# A wrapper left without braces (\boldsymbol\Sigma) lays out what follows it: dropped too.
LAYOUT |= set("""mathbb mathcal mathscr mathfrak mathrm mathsf mathit mathbf mathnormal operatorname
boldsymbol bm text textup textrm textit textbf textsf texttt textsc emph mbox hbox overline underline
widehat widetilde hat tilde bar check vec dot ddot acute grave breve""".split())
WRAP = re.compile(r"\\(mathbb|mathcal|mathscr|mathfrak|mathrm|mathsf|mathit|mathbf|mathnormal|operatorname\*?|"
                  r"boldsymbol|bm|text|textup|textrm|textit|textbf|textsf|texttt|textsc|emph|mbox|hbox|"
                  r"overline|underline|widehat|widetilde|hat|tilde|bar|check|vec|dot|ddot|acute|grave|breve)"
                  r"\s*\{([^{}]*)\}")
# The same wrappers around a single letter, with no braces: \mathbb R.
WRAP1 = re.compile(r"\\(mathbb|mathcal|mathscr|mathfrak|mathrm|mathsf|mathit|mathbf|boldsymbol|bm)\s+(\w)")
MATH_ENVS = "equation|align|alignat|gather|multline|eqnarray|displaymath|flalign"
MATH = re.compile(r"\$\$(.+?)\$\$|\\\[(.+?)\\\]|\$(.+?)\$|\\\((.+?)\\\)|"
                  r"\\begin\{(" + MATH_ENVS + r")\*?\}(.+?)\\end\{\5\*?\}", re.S)
REF = re.compile(r"\\(?:[cC]ref|ref|eqref|autoref|Cref)\{([^}]*)\}")
CITE = re.compile(r"~?\\cite[pt]?\*?(?:\[([^\]]*)\])?(?:\[([^\]]*)\])?\{[^}]*\}")
DROP = re.compile(r"\\(?:label|uses|proves|illustrates|index|tag|hypertarget|phantomsection)\*?\{[^}]*\}")


def _wrapped(m):
    cmd, arg = m.group(1), m.group(2)
    if cmd == "mathbb":
        return "".join(site_map.BLACKBOARD.get(c, c) for c in arg)
    if cmd in ("mathcal", "mathscr"):
        return "".join(site_map.SCRIPT.get(c, c) for c in arg)
    return f" {arg} " if cmd.startswith(("text", "operatorname", "mbox", "hbox", "emph")) else arg


def _math(t):
    """Maths as text: its letters and symbols, with no layout."""
    t = DROP.sub(" ", t)
    t = re.sub(r"(\\[A-Za-z]+)(?=\\)", r"\1 ", t)   # \in\mathbb{V}: the command ends before the next
    t = WRAP1.sub(_wrapped, t)
    t = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\{[^}]*\})?", " ", t)
    t = re.sub(r"\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"(\1)/(\2)", t)
    t = re.sub(r"\\[dt]?frac\s*(\w)\s*(\w)", r"\1/\2", t)
    for _ in range(3):   # wrappers inside wrappers
        t = WRAP.sub(_wrapped, t)
    t = re.sub(r"\\([A-Za-z]+)\*?", lambda k: f" {SYMBOL[k.group(1)]} " if k.group(1) in SYMBOL
               else " " if k.group(1) in LAYOUT else f" {k.group(1)} ", t)
    t = re.sub(r"\\[,;:!> ]|\\\\|&", " ", t)
    t = t.replace("\\{", "{").replace("\\}", "}").replace("\\|", "‖").replace("\\", " ")
    t = re.sub(r"(?<![\\])[{}]", "", t)
    t = re.sub(r"\s*([_^])\s*", r"\1", t)
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"\s+([)\],;:])|([(\[])\s+", lambda k: k.group(1) or k.group(2), t)
    t = re.sub(r"(?<=[^\s(,=+<>|-])\s+(?=\()", "", t)   # f (x) and π (M): no space before (
    return t.strip()


def _math_in_text(m):
    inline = m.group(3) if m.group(3) is not None else m.group(4)
    if inline is not None:
        return _math(inline)
    return " " + _math(next(g for g in (m.group(1), m.group(2), m.group(6)) if g is not None)) + " "


def skip_title(body):
    """The body of a statement without its optional [title]."""
    s = body.lstrip()
    if not s.startswith("["):
        return body
    depth = 0
    for i, c in enumerate(s):
        depth += c in "[{"
        depth -= c in "]}"
        if depth == 0:
            return s[i + 1:]
    return body


def plain_text(tex, names):
    """A statement or proof as plain text; names maps labels to their numbers (names_of)."""
    s = DROP.sub(" ", site_map.without_literature(skip_title(tex)))
    s = REF.sub(lambda m: names.get(m.group(1).split(",")[0].strip(), ""), s)
    s = CITE.sub(lambda m: f" [{m.group(2) or m.group(1) or '…'}]", s)
    s = MATH.sub(_math_in_text, s)
    s = re.sub(r"\\item(?:\[([^\]]*)\])?", lambda m: f" {m.group(1) or '•'} ", s)
    s = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\[[^\]]*\])?", " ", s)
    s = re.sub(r"\\([`'^\"~=.]|[vuHcr](?=[{\s]))\s*\{?([A-Za-z])\}?",
               lambda m: unicodedata.normalize("NFC", m.group(2) + site_map.ACCENTS[m.group(1)]), s)
    for _ in range(3):
        s = WRAP.sub(_wrapped, s)
    s = s.replace("---", "—").replace("--", "–").replace("``", "“").replace("''", "”").replace("~", " ")
    s = re.sub(r"\\([A-Za-z]+)\*?", lambda k: SYMBOL.get(k.group(1), " "), s)
    s = re.sub(r"\\[,;:!> ]|\\\\", " ", s)
    s = s.replace("\\&", "&").replace("\\%", "%").replace("\\_", "_").replace("\\", " ")
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\s+([,.;:)])", r"\1", re.sub(r"\s+", " ", s))
    return s.strip()


def names_of(src):
    """label -> its number, as \\ref prints it (the sources write "Theorem~\\ref{...}")."""
    out = {s["label"]: s["num"] for s in src["statements"]}
    out.update({e["label"]: e["page"] for e in src["entries"] if e["label"]})
    out.update({s["label"]: s["num"] for s in src["subsections"] if s["label"]})
    out.update({f["label"]: f["num"] for f in src["figures"] if f["label"]})
    for alias, label in src["aliases"].items():
        if label in out:
            out[alias] = out[label]
    return out


def read_tags():
    """label -> permanent tag (latex/tags)."""
    out = {}
    for line in (ROOT / "latex" / "tags").read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) == 2 and not line.startswith("#"):
            out[parts[1]] = parts[0]
    return out


def main_results(src):
    """The theorems that no other statement uses, in its statement or in its proof."""
    kind = {s["label"]: s["kind"] for s in src["statements"]}
    used = set()
    for v, d in src["deps"].items():
        if kind.get(v) in STRONG:
            used.update(u for u in d["statement"] + d["proof"] if u != v)
    return {s["label"] for s in src["statements"] if s["kind"] == "theorem" and s["label"] not in used}


def git_commit():
    out = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True)
    return out.stdout.strip() or "unknown"


def build(src=None, flags=None):
    """The index, as the data of index.json."""
    import msc
    import pages
    src = src or site_map.read(layout.LATEX)
    if flags is None:
        import status
        flags = status.classify(src)
    tags = read_tags()
    mains = main_results(src)

    areas = []
    area_of = {}
    for part, title, _ in layout.PARTS:
        stem = f"{part}/00-about"
        area_of[part] = len(areas)
        intro = next((e for e in src["entries"] if e["file"] == stem), None)
        areas.append([layout.unnumbered(part), title, part[:2] + "-XX", layout.myst_slug(stem),
                      (intro["label"] or "").replace(":", "-") if intro else ""])

    classes = msc.read()
    codes = {e["stem"]: e for e in msc.read_entries(classes)}
    tag_of_page = page_tags.current()
    leads_to = {}
    for old, new in page_tags.forwards(tag_of_page).items():
        leads_to.setdefault(new, []).append(old)
    entries = []
    entry_of = {}
    for e in src["entries"]:
        part = layout.part_of(e["file"])
        c = codes.get(e["file"], {})
        entry_of[e["n"]] = len(entries)
        tag = tag_of_page.get(e["label"], "")
        entries.append([e["file"], e["page"], site_map.plain(e["title"]),
                        area_of.get(part, -1), c.get("primary", ""), " ".join(c.get("secondary", [])),
                        layout.myst_slug(e["file"]), (e["label"] or "").replace(":", "-"),
                        1 if layout.is_intro(e["file"]) else 0, tag,
                        " ".join(filter(None, [tags.get(e["label"], ""), *leads_to.get(tag, [])]))])

    statements = []
    for s in src["statements"]:
        statements.append([s["label"], s["kind"], s["num"], site_map.plain(s["title"]),
                           tags.get(s["label"], ""), entry_of.get(s["section"], -1),
                           FLAG.get(flags.get(s["label"]), ""), 1 if s["label"] in mains else 0])

    # The number of pages under each class: its subject and the classes above it.
    under = {}
    for e in codes.values():
        p = e["primary"]
        for code in (p, p[:3] + "xx", p[:2] + "-XX"):
            under[code] = under.get(code, 0) + 1
    rows = []
    for code, record in classes.items():
        rank = msc.rank_of(code)
        rows.append([code, pages.plain(msc.title(code, record)), 9 if rank is None else rank,
                     under.get(code, 0)])

    return dict(built=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), commit=git_commit()[:7],
                areas=areas, entries=entries, statements=statements, classes=rows)


def text_id(labels, statements, proofs):
    """The id of a text: the SHA-256 of its labels, in order, the texts of its statements and
    its proofs with the number of the statement each proves, as one JSON array (UTF-8, no
    spaces), so the same on every machine and every version of Python."""
    blob = json.dumps(["modernmath-search-text", TEXT_FORMAT, labels, statements, proofs],
                      ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def text_file(tid):
    return f"text-{tid[:16]}.json"


def build_text(src=None):
    """The text index, as the data of the text file: the label and the text of each
    statement, in the order of the statements of the index, and the text of each proof, with
    the number of the statement it proves in that order; and its id (text_id)."""
    src = src or site_map.read(layout.LATEX)
    names = names_of(src)
    labels = [s["label"] for s in src["statements"]]
    number = {label: i for i, label in enumerate(labels)}
    proofs = []
    for p in src["proofs"]:
        i = number.get(p["target"])
        text = plain_text(p["text"], names) if i is not None else ""
        if text:
            proofs.append([i, text])
    statements = [plain_text(s["text"], names) for s in src["statements"]]
    return dict(format=TEXT_FORMAT, id=text_id(labels, statements, proofs), labels=labels,
                statements=statements, proofs=proofs)


def check(data, text):
    """What keeps the index data and the text from being written together: [] if nothing.
    They must come from the same build (the same labels in the same order) and hold well
    formed rows, every label once, and the text's id must be that of its contents."""
    out = []
    labels = [s[0] if isinstance(s, list) and s else None for s in data.get("statements", [])]
    if not all(isinstance(x, str) and x for x in labels):
        out.append("a statement of the index has no label")
    dup = sorted({x for x in labels if labels.count(x) > 1}) if len(set(labels)) != len(labels) else []
    if dup:
        out.append("labels of more than one statement: " + ", ".join(map(str, dup[:10])))
    t_labels, t_statements, proofs = text.get("labels"), text.get("statements"), text.get("proofs")
    if text.get("format") != TEXT_FORMAT:
        out.append(f"the text is not of form {TEXT_FORMAT}")
    if t_labels != labels:
        out.append("the labels of the text are not those of the index, in the same order")
    if not (isinstance(t_statements, list) and len(t_statements) == len(labels)
            and all(isinstance(x, str) for x in t_statements)):
        out.append("the text does not hold one text for each statement of the index")
    if not (isinstance(proofs, list) and all(
            isinstance(p, list) and len(p) == 2 and type(p[0]) is int and 0 <= p[0] < len(labels)
            and isinstance(p[1], str) and p[1] for p in proofs)):
        out.append("a proof of the text is not [number of a statement, text]")
    if not out and text.get("id") != text_id(t_labels, t_statements, proofs):
        out.append("the id of the text is not that of its contents")
    return out


def write(site, data=None, text=None):
    """Writes SITE/search/ and returns it; the index names the text file and gives its id and
    its numbers of rows. Exits if check() finds anything."""
    src = site_map.read(layout.LATEX) if data is None or text is None else None
    data = data or build(src)
    text = text or build_text(src)
    problems = check(data, text)
    if problems:
        sys.exit("search: the index and the text cannot be written together: " + "; ".join(problems))
    name = text_file(text["id"])
    data = dict(data, text=dict(file=name, id=text["id"], statements=len(text["statements"]),
                                proofs=len(text["proofs"])))
    out = Path(site) / "search"
    out.mkdir(parents=True, exist_ok=True)
    # The files of the form before index-v2.json (index.json, text.json) and the texts of
    # other builds: never left beside the new ones.
    for old in [out / "index.json", *out.glob("text*.json")]:
        if old.name != name:
            old.unlink(missing_ok=True)
    for fname, d in ((INDEX, data), (name, text)):
        (out / fname).write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")),
                                 encoding="utf-8", newline="\n")
    shutil.copyfile(HERE / "search.js", out / "search.js")
    page = (HERE / "search.html").read_text(encoding="utf-8")
    (out / "index.html").write_text(page, encoding="utf-8", newline="\n")
    return out


def summary(data):
    entries = [e for e in data["entries"] if not e[8]]
    return (f"{len(data['statements'])} statements ({sum(1 for s in data['statements'] if s[3])} with "
            f"titles, {sum(1 for s in data['statements'] if s[7])} main results), {len(entries)} entries, "
            f"{len(data['areas'])} areas, {len(data['classes'])} classes of MSC2020 "
            f"({sum(1 for c in data['classes'] if c[3])} with pages under them)")


def main(argv):
    if argv[:1] == ["--check"]:
        src = site_map.read(layout.LATEX)
        data, text = build(src), build_text(src)
        problems = check(data, text)
        print(summary(data) + f"; text of {len(text['statements'])} statements and "
              f"{len(text['proofs'])} proofs, {text_file(text['id'])}")
        if problems:
            sys.exit("search: " + "; ".join(problems))
        return
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    src = site_map.read(layout.LATEX)
    data, text = build(src), build_text(src)
    out = write(argv[0], data, text)
    size = (out / INDEX).stat().st_size
    tsize = (out / text_file(text["id"])).stat().st_size
    print(f"search: {summary(data)}; index {size // 1024} KiB, text of the statements and "
          f"{len(text['proofs'])} proofs {tsize // 1024} KiB, in {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
