#!/usr/bin/env python3
"""Obsidian vaults of ModernMath: a "second brain" arranged in the tree of MSC2020.

Writes one vault for the whole encyclopaedia and, with --split area, one vault for each
area of MSC2020 that holds pages. Everything is read from the repository, through the
same tools that build the two sites, so the vaults can be rebuilt whenever ModernMath
changes:

  * the tree: msc/MSC_2020.csv, msc/encoding-fixes.tsv and msc/entries.tsv (msc/tools/msc.py);
  * the pages ("entries" in the code): the MyST sources in myst/<area>/, with the numbers, the \\uses lists, the
    proofs and the figures of their LaTeX twins (latex/tools/site_map.py);
  * the flags of the results (latex/tools/status.py) and the formal links (formal/);
  * the bibliography: references/*.bib.

A vault is a folder of Markdown files with an .obsidian/ folder of settings:

  ModernMath.md                         the root of the tree (rank 0): the front page
  How to use this vault.md
  46-XX Functional analysis/            an area (rank 1), with its note and introduction
    46-XX Functional analysis.md
    46Bxx/                              a sub-area (rank 2)
      46Bxx Normed linear spaces ….md
      46B20/                            a subject (rank 3)
        46B20 Geometry and structure ….md
        Uniform convexity and uniform smoothness.md      a page (rank 4)
  References/<key>.md                   one note per work cited
  Figures/<name>.svg
  Elsewhere in ModernMath/              (area vaults) stubs of pages of other areas
  ModernMath pages.base, References.base                 Obsidian Bases (tables)

Each page lies in the folder of the subject of its primary code. Its statements are
callouts with their LaTeX numbers, block ids (their MyST labels) and flags; references to
statements are links to their blocks, citations are links to the notes of the works, and
each statement ends with what it uses and what uses it. Primary and secondary codes are
properties, links to the notes of their classes and nested tags (#msc/46-XX/46Bxx/46B20).

Usage:
  python3 tools/obsidian/make_vaults.py OUTDIR [--split none|area] [--only 46-XX,22-XX]

Standard library only, besides PyYAML, which formal/ already needs.
"""

import argparse
import json
import re
import shutil
import sys
import tempfile
import urllib.parse
from collections import OrderedDict, defaultdict
from pathlib import Path

if __package__:
    from .vault_sync import check_root, install_pages
else:
    from vault_sync import check_root, install_pages

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "latex" / "tools"))
sys.path.insert(0, str(ROOT / "msc" / "tools"))
sys.path.insert(0, str(ROOT / "formal" / "tools"))
import layout  # noqa: E402
import site_map  # noqa: E402
import status as result_status  # noqa: E402
import formal  # noqa: E402
import msc  # noqa: E402

SITE = layout.SITE
REPO = layout.REPO
KIND_NAME = dict(site_map.KIND_NAME, proof="Proof")
RESULT_KINDS = ("theorem", "proposition", "corollary", "lemma", "conjecture")
STATUS_WORD = {"certified": "certified by a proof assistant", "published": "published",
               "preprint": "only in preprints"}
PREPRINT_TYPES = result_status.PREPRINT_TYPES

AREA_COLOURS = ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f", "#edc948",
                "#b07aa1", "#ff9da7", "#9c755f", "#17becf", "#bcbd22", "#8c564b"]
CLASS_COLOUR, REF_COLOUR, EXT_COLOUR = "#3b3b58", "#b8b8b8", "#dcdcdc"

WARNINGS = []


def warn(msg):
    WARNINGS.append(msg)


# ------------------------------------------------------------------------- names

def plain(tex):
    """A title as plain text (maths in Unicode), as the sites write titles."""
    return site_map.plain(site_map.untex(tex or ""))


def safe_name(s, limit=None):
    """A file name that Obsidian, Windows, macOS and Linux all accept and that wikilinks
    can name: no / \\ : * ? " < > | # ^ [ ]."""
    s = s.replace(": ", " – ").replace(":", " –").replace("*", "∗").replace("/", "∕")
    s = s.replace('"', "”").replace("\\", "")
    s = re.sub(r"[<>|?#^\[\]]", "", s)
    s = re.sub(r"\s+", " ", s).strip().rstrip(".").strip()
    if limit and len(s) > limit:
        cut = s[:limit].rsplit(" ", 1)[0].rstrip(",;:–- ")
        s = cut + "…"
    return s


def block_id(label):
    """An Obsidian block id: letters, digits and hyphens."""
    return re.sub(r"[^A-Za-z0-9-]", "-", label)


def heading_fragment(text):
    """The part of a heading that a link [[Note#…]] names: Obsidian drops # | ^ : [ ]."""
    t = re.sub(r"[#|^:\[\]]", " ", text)
    return re.sub(r"\s+", " ", t).strip()


def yaml_value(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join(yaml_value(x) for x in v) + "]"
    return json.dumps(str(v), ensure_ascii=False)


def frontmatter(d):
    lines = ["---"]
    for k, v in d.items():
        if v is None or v == [] or v == "":
            continue
        lines.append(f"{k}: {yaml_value(v)}")
    lines.append("---")
    return "\n".join(lines)


def area_code(folder):
    return folder[:2] + "-XX"


def tag_path(code):
    """Nested tag for a class: msc/46-XX/46Bxx/46B20."""
    parts = []
    if msc.SUBJECT.fullmatch(code):
        parts = [code[:2] + "-XX", code[:3] + "xx", code]
    elif msc.SUBAREA.fullmatch(code):
        parts = [code[:2] + "-XX", code]
    else:
        parts = [code]
    return "/".join(parts)


# ---------------------------------------------------------------------- bibliography

BIB_ENTRY = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.S)


def read_bib():
    """key -> {"type", fields...}, from the .bib files that the sites use."""
    out = {}
    for path in layout.bibliographies():
        text = path.read_text(encoding="utf-8")
        for m in BIB_ENTRY.finditer(text):
            kind, key = m.group(1).lower(), m.group(2)
            if kind in ("string", "comment", "preamble"):
                continue
            i, fields = m.end(), {}
            while i < len(text):
                while i < len(text) and text[i] in " \t\r\n,":
                    i += 1
                if i >= len(text) or text[i] == "}":
                    break
                fm = re.match(r"([A-Za-z_-]+)\s*=\s*", text[i:])
                if not fm:
                    break
                name, i = fm.group(1).lower(), i + fm.end()
                if text[i] == "{":
                    value, i = site_map.balanced(text, i)
                elif text[i] == '"':
                    j = text.index('"', i + 1)
                    value, i = text[i + 1:j], j + 1
                else:
                    vm = re.match(r"[^,}\s]+", text[i:])
                    value, i = vm.group(0), i + vm.end()
                fields[name] = " ".join(value.split())
            if key not in out:
                out[key] = dict(type=kind, file=path.name, **fields)
    return out


def split_names(s):
    names, depth, cur = [], 0, ""
    for tok in re.split(r"(\s+and\s+|[{}])", s or ""):
        if tok == "{":
            depth += 1
        elif tok == "}":
            depth -= 1
        if depth == 0 and re.fullmatch(r"\s+and\s+", tok or ""):
            names.append(cur)
            cur = ""
        else:
            cur += tok or ""
    if cur.strip():
        names.append(cur)
    return [n.strip() for n in names if n.strip()]


def person(name):
    """("First Last", "Last") from a BibTeX name."""
    if "," in name:
        last, first = [x.strip() for x in name.split(",", 1)]
        full = f"{first} {last}".strip()
    else:
        full = name
        last = name.split()[-1] if name.split() else name
    return plain(full), plain(last)


def text_keep_math(tex):
    """BibTeX text for a note body: accents and braces resolved, maths kept for MathJax."""
    out = []
    for k, part in enumerate(re.split(r"(\$[^$]*\$)", tex or "")):
        out.append(part if k % 2 else site_map.plain(part))
    return re.sub(r"\s+", " ", "".join(out)).strip()


class Work:
    def __init__(self, key, rec):
        self.key, self.rec = key, rec
        people = split_names(rec.get("author") or rec.get("editor") or "")
        self.people = [person(p) for p in people]
        self.year = plain(rec.get("year", "")) or "n.d."
        lasts = [p[1] for p in self.people] or [key]
        if len(lasts) <= 3:
            who = lasts[0] if len(lasts) == 1 else ", ".join(lasts[:-1]) + " and " + lasts[-1]
        else:
            who = lasts[0] + " et al."
        self.who = who
        self.ylabel = self.year            # 2026a, 2026b, ... when the label is shared
        self.short = f"{who} {self.year}"
        self.status = "preprint" if rec["type"] in PREPRINT_TYPES else "published"
        self.title = text_keep_math(rec.get("title", ""))
        self.title_plain = plain(rec.get("title", ""))

    def citation(self):
        r = self.rec
        names = [p[0] for p in self.people]
        who = names[0] if len(names) == 1 else (", ".join(names[:-1]) + " and " + names[-1] if names else "")
        if "author" not in r and "editor" in r and names:
            who += " (ed.)" if len(names) == 1 else " (eds.)"
        bits = []
        if r["type"] in ("article",):
            j = text_keep_math(r.get("journal", ""))
            vol = r.get("volume", "")
            num = f" ({r['number']})" if r.get("number") else ""
            bits.append(f"{j} {vol}{num}".strip())
        elif r["type"] in ("incollection", "inproceedings", "inbook"):
            if r.get("booktitle"):
                bits.append("in *" + text_keep_math(r["booktitle"]) + "*")
        if r.get("series"):
            bits.append(text_keep_math(r["series"]) + (f" {r['volume']}" if r["type"] != "article" and r.get("volume") else ""))
        if r.get("edition"):
            bits.append(text_keep_math(r["edition"]) + " edition")
        if r.get("publisher"):
            bits.append(text_keep_math(r["publisher"]) + (", " + text_keep_math(r["address"]) if r.get("address") else ""))
        if r.get("howpublished"):
            bits.append(text_keep_math(r["howpublished"]))
        bits.append(self.year)
        if r.get("pages"):
            bits.append("pp. " + r["pages"].replace("--", "–"))
        if r.get("note"):
            bits.append(text_keep_math(r["note"]))
        line = f"{who}, *{self.title}*" if who else f"*{self.title}*"
        line += ". " + ", ".join(b for b in bits if b) + "."
        links = []
        if r.get("doi"):
            links.append(f"[doi:{r['doi']}](https://doi.org/{r['doi']})")
        if r.get("eprint") and (r.get("archiveprefix", "").lower() == "arxiv" or "arxiv" in r.get("howpublished", "").lower()):
            links.append(f"[arXiv:{r['eprint']}](https://arxiv.org/abs/{r['eprint']})")
        if r.get("mrnumber"):
            mr = re.sub(r"\D", "", r["mrnumber"].split()[0])
            links.append(f"[MR{mr}](https://mathscinet.ams.org/mathscinet-getitem?mr={mr})")
        if r.get("url") and not r.get("doi"):
            links.append(f"[link]({r['url']})")
        if links:
            line += " " + " · ".join(links)
        return line


# --------------------------------------------------------------------------- MyST

TARGET = re.compile(r"^\((?P<label>[^)\s]+)\)=\s*$")
DIRECTIVE = re.compile(r"^(?P<fence>:{3,}|`{3,})\{(?P<name>[\w:-]+)\}\s*(?P<arg>.*?)\s*$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
OPTION = re.compile(r"^:([\w-]+):\s*(.*?)\s*$")
EQ_CLOSE = re.compile(r"^(?P<pre>.*?)\$\$\s*\((?P<label>eq-[^)\s]+)\)\s*$")
ROLE = re.compile(r"\{(?P<role>prf:ref|eq|numref|ref|cite(?::[tp])?)\}`(?P<arg>[^`]+)`")
MDLINK = re.compile(r"\[(?P<text>(?:[^\[\]]|\[[^\[\]]*\])*)\]\(#(?P<label>[^)\s]+)\)")


def parse(lines):
    """MyST lines -> blocks: heading, directive (body parsed for prf, figure and table)
    and line. A target line (label)= attaches to the next heading or directive."""
    blocks, i, pending = [], 0, None
    while i < len(lines):
        line = lines[i]
        m = TARGET.match(line)
        if m:
            pending = m.group("label")
            i += 1
            continue
        m = DIRECTIVE.match(line)
        if m:
            fence, j, opts = m.group("fence"), i + 1, {}
            while j < len(lines) and OPTION.match(lines[j]):
                k, v = OPTION.match(lines[j]).groups()
                opts[k] = v
                j += 1
            k = j
            while k < len(lines) and lines[k].strip() != fence:
                k += 1
            name = m.group("name")
            body = lines[j:k]
            if name.startswith("prf:") or name in ("figure", "table"):
                body = parse(body)
            blocks.append(dict(t="dir", name=name, arg=m.group("arg"), opts=opts, body=body,
                               target=pending))
            pending, i = None, k + 1
            continue
        m = HEADING.match(line)
        if m:
            blocks.append(dict(t="h", level=len(m.group(1)), text=m.group(2), target=pending))
            pending, i = None, i + 1
            continue
        blocks.append(dict(t="line", text=line))
        i += 1
    return blocks


DISPLAY = re.compile(r"\$\$.*?(?:\$\$|\Z)", re.S)
INLINE = re.compile(r"(?<![\\$])\$(?!\$)((?:\\.|[^$\\])+?)\$(?!\$)", re.S)


def tidy_inline_math(text, escape=True):
    """Inline maths as Obsidian and Quartz read it. MyST takes "$\\delta $" as maths;
    Obsidian does not let a space follow the opening dollar or precede the closing one,
    and pairs the dollars differently. The spaces inside the dollars are dropped (they
    change nothing in the formula); display maths ($$...$$, or an opening $$ whose closing
    line comes later) is left alone."""
    def prose(t):
        # Between the maths: an asterisk next to a hyphen (C*-algebra, weak-*) is escaped,
        # since it would otherwise pair with another as emphasis across a formula. Asterisks
        # of emphasis (*uniformly convex*) are never next to a hyphen and are kept.
        parts = INLINE.split(t)
        for k in range(0, len(parts) if escape else 0, 2):
            parts[k] = re.sub(r"(?<!\\)(?:(?<=-)\*|\*(?=-))", r"\\*", parts[k])
        for k in range(1, len(parts), 2):
            # An asterisk in inline maths ($*$, $a^*$) is written \ast{}, the same symbol,
            # so that it cannot pair with an asterisk of emphasis around the formula
            # (*Banach $*$-algebra*). Starred commands (\operatorname*) keep theirs.
            math = re.sub(r"(?<![A-Za-z\\])\*", r"\\ast{}", parts[k].strip())
            parts[k] = "$" + math + "$"
        return "".join(parts)

    out, pos = [], 0
    for m in DISPLAY.finditer(text):
        out.append(prose(text[pos:m.start()]))
        out.append(m.group())
        pos = m.end()
    out.append(prose(text[pos:]))
    return "".join(out)


LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s")


def unwrap(lines):
    """Join the lines of each paragraph. The MyST sources wrap paragraphs at about 80
    characters; CommonMark reads a single line break as a space, but Obsidian's reading
    view and Quartz show it as a line break. List items, table rows, headings and display
    maths keep their lines."""
    out, math = [], False
    for line in lines:
        s = line.strip()
        if math:
            out.append(line)
            math = not s.endswith("$$")
            continue
        if s.startswith("$$"):
            out.append(line)
            math = s == "$$" or not s.endswith("$$")
            continue
        prev = out[-1].strip() if out else ""
        if (not s or not prev or s.startswith(("|", "#", ">", "^", "```", "!["))
                or prev.startswith(("|", "#", "^", "```", "![")) or prev.endswith("$$")
                or LIST_ITEM.match(line) or line.endswith("  ")):
            out.append(line)
        else:
            out[-1] = out[-1].rstrip() + " " + s
    return out


# ------------------------------------------------------------------------ the data

class Anchor:
    """Where a label points: the stem of its page, the fragment in the note (#^id or
    #Heading or None for the page), the text a reference shows, and its kind."""

    def __init__(self, stem, frag, text, kind, label):
        self.stem, self.frag, self.text, self.kind, self.label = stem, frag, text, kind, label


class ModernMath:
    """Everything read from the repository, once."""

    def __init__(self):
        classes = msc.read()
        entries = msc.read_entries(classes)
        nodes, forms, tree, crossref, _ = msc.database(classes, entries)
        self.nodes = {n["id"]: n for n in nodes if n["kind"] != "entry"}
        self.forms = {n["id"]: n for n in forms}
        self.children = defaultdict(list)
        for n in nodes:
            if n["kind"] not in ("entry", "root") and n["parent"]:
                self.children[n["parent"]].append(n["id"])
        self.crossref = [x for x in crossref if x["type"] != msc.SECONDARY]
        self.codes = {e["stem"]: e for e in entries}          # stem -> primary, secondary, note
        self.src = site_map.read(layout.LATEX)
        self.flags = result_status.classify(self.src)
        self.formal = formal.Formal()
        self.bib = {k: Work(k, r) for k, r in read_bib().items()}
        same = defaultdict(list)
        for w in self.bib.values():
            same[(w.who, w.year)].append(w)
        for ws in same.values():
            if len(ws) > 1:
                for i, w in enumerate(sorted(ws, key=lambda w: (w.title_plain.lower(), w.key))):
                    w.ylabel = w.year + "abcdefghijklmnopqrstuvwxyz"[i % 26]
                    w.short = f"{w.who} {w.ylabel}"
        self.entry = {e["file"]: e for e in self.src["entries"]}  # stem -> section data
        self.by_section = {e["n"]: e for e in self.src["entries"]}
        self.stmt = {s["label"]: s for s in self.src["statements"]}
        self.stmt_myst = {l.replace(":", "-", 1): s for l, s in self.stmt.items()}
        self.users = defaultdict(list)
        for v, d in self.src["deps"].items():
            for u in d["statement"] + d["proof"]:
                if u in self.stmt and v in self.stmt and u != v and v not in self.users[u]:
                    self.users[u].append(v)
        self.proofs_by_file = defaultdict(list)
        self.proofs_by_target = defaultdict(list)
        for p in self.src["proofs"]:
            self.proofs_by_file[p["file"]].append(p)
            self.proofs_by_target[p["target"]].append(p)
        self.figures = {f["label"]: f for f in self.src["figures"] if f["label"]}
        self.stmt_pos = {s["label"]: i for i, s in enumerate(self.src["statements"])}
        self.stems = layout.stems()
        self.docs = {}
        for stem in self.stems:
            path = ROOT / layout.myst_rel(stem)
            # The page's metadata (a front matter of MyST, as in myst/index.md) is not text.
            text = re.sub(r"\A---\n.*?\n---\n", "", path.read_text(encoding="utf-8"), flags=re.S)
            self.docs[stem] = parse(text.split("\n"))
        self.anchors = {}
        self.eq_numbers = {}
        self.index()
        self.entry_edges()

    # Labels -------------------------------------------------------------------
    def stmt_text(self, s):
        return f'{KIND_NAME.get(s["kind"], s["kind"].capitalize())} {s["num"]}'

    def index(self):
        for stem in self.stems:
            proofs = list(self.proofs_by_file.get(stem, []))
            counters = {"eq": 0, "table": 0, "proof": 0}

            def walk(blocks, enclosing):
                for b in blocks:
                    if b["t"] == "h":
                        if b["target"]:
                            frag = None if b["level"] == 1 else "#" + heading_fragment(b["text"])
                            self.anchors[b["target"]] = Anchor(stem, frag, plain(b["text"]),
                                                               "page" if b["level"] == 1 else "section",
                                                               b["target"])
                    elif b["t"] == "dir":
                        name, here = b["name"], enclosing
                        if name == "prf:proof":
                            k = counters["proof"]
                            counters["proof"] += 1
                            target = proofs[k]["target"] if k < len(proofs) else None
                            b["proof_of"] = target
                            b["proof_follows"] = proofs[k]["follows"] if k < len(proofs) else False
                            if target:
                                mylabel = target.replace(":", "-", 1)
                                bid = "proof-" + block_id(mylabel)
                                s = self.stmt.get(target)
                                txt = f"proof of {self.stmt_text(s)}" if s else "proof"
                                self.anchors["proof-" + mylabel] = Anchor(stem, "#^" + bid, txt, "proof",
                                                                          "proof-" + mylabel)
                                here = bid
                            else:
                                warn(f"{stem}: a proof with no LaTeX twin")
                        elif name.startswith("prf:"):
                            label = b["opts"].get("label")
                            s = self.stmt_myst.get(label)
                            if label and s:
                                self.anchors[label] = Anchor(stem, "#^" + block_id(label), self.stmt_text(s),
                                                             "statement", label)
                                here = block_id(label)
                            elif label:
                                warn(f"{stem}: statement {label} has no LaTeX twin")
                        elif name == "figure":
                            label = b["opts"].get("name")
                            if label:
                                f = self.figures.get(label.replace("-", ":", 1))
                                txt = f"Figure {f['num']}" if f else "Figure"
                                self.anchors[label] = Anchor(stem, "#^" + block_id(label), txt, "figure", label)
                                here = block_id(label)
                        elif name == "table":
                            label = b["opts"].get("name")
                            counters["table"] += 1
                            if label:
                                self.anchors[label] = Anchor(stem, "#^" + block_id(label),
                                                             f"Table {counters['table']}", "table", label)
                                here = block_id(label)
                        if isinstance(b["body"], list) and b["body"] and isinstance(b["body"][0], dict):
                            walk(b["body"], here)
                    elif b["t"] == "line":
                        m = EQ_CLOSE.match(b["text"])
                        if m:
                            counters["eq"] += 1
                            label = m.group("label")
                            self.eq_numbers[label] = counters["eq"]
                            frag = "#^" + (enclosing or block_id(label))
                            b["eq"] = (label, counters["eq"], enclosing is None)
                            self.anchors[label] = Anchor(stem, frag, f"({counters['eq']})", "equation", label)

            walk(self.docs[stem], None)

    def entry_edges(self):
        """Edges between entries (stem -> stems it rests on), from the \\uses lists."""
        sec_file = {e["n"]: e["file"] for e in self.src["entries"]}
        self.rests_on = defaultdict(set)
        for v, d in self.src["deps"].items():
            if v not in self.stmt:
                continue
            b = self.stmt[v]["file"]
            for u in d["statement"]:
                if u in self.stmt and self.stmt[u]["file"] != b:
                    self.rests_on[b].add(self.stmt[u]["file"])
        for p in self.src["proofs"]:
            for u in p["uses"]:
                if u in self.stmt and self.stmt[u]["file"] != p["file"]:
                    self.rests_on[p["file"]].add(self.stmt[u]["file"])
        self.used_by = defaultdict(set)
        for b, us in self.rests_on.items():
            for a in us:
                self.used_by[a].add(b)
        self.proofs_in = defaultdict(set)   # stem -> stems holding proofs of its statements
        self.proves_for = defaultdict(set)
        for p in self.src["proofs"]:
            s = self.stmt.get(p["target"])
            if s and s["file"] != p["file"]:
                self.proofs_in[s["file"]].add(p["file"])
                self.proves_for[p["file"]].add(s["file"])
        self.sec_file = sec_file

    # Helpers -------------------------------------------------------------------
    def order_labels(self, labels):
        return sorted(labels, key=lambda l: self.stmt_pos.get(l, 1e9))

    def order(self, stems):
        pos = {s: i for i, s in enumerate(self.stems)}
        return sorted(stems, key=lambda s: pos.get(s, 1e9))

    def title(self, stem):
        if stem == layout.FRONT:
            return "ModernMath"
        return self.entry[stem]["title"] if stem in self.entry else stem

    def h1(self, stem):
        for b in self.docs[stem]:
            if b["t"] == "h" and b["level"] == 1:
                return b["text"]
        return self.title(stem)

    def class_title(self, code):
        n = self.nodes.get(code) or self.forms.get(code)
        return n["title"] if n else code

    def class_plain(self, code):
        return plain(re.sub(r"\\\((.*?)\\\)", r"$\1$", self.class_title(code)).replace("\\{", "{").replace("\\}", "}"))

    def class_markdown(self, code):
        t = self.class_title(code).replace("\\{", "{").replace("\\}", "}").replace("\\dots", "…")
        return re.sub(r"\\\((.*?)\\\)", r"$\1$", t)

    def ancestors(self, code):
        out = []
        while code and code != msc.ROOT:
            out.append(code)
            n = self.nodes.get(code)
            code = n["parent"] if n else None
        return list(reversed(out))

    def url(self, stem):
        return f"{SITE}/{layout.myst_slug(stem)}"

    def latex_url(self, stem):
        e = self.entry.get(stem)
        return f"{SITE}/latex/{e['label'].replace(':', '-')}.html" if e and e["label"] else f"{SITE}/latex/"

    def source_url(self, stem):
        return f"{REPO}/blob/{layout.BRANCH}/{layout.myst_rel(stem)}"


# --------------------------------------------------------------------------- vaults

class Note:
    def __init__(self, key, folder, base):
        self.key, self.folder, self.base = key, folder, base
        self.text = None

    @property
    def path(self):
        return f"{self.folder}/{self.base}.md" if self.folder else f"{self.base}.md"


class Vault:
    """One vault: the whole of ModernMath (area None) or one area."""

    def __init__(self, mm, outdir, area=None):
        self.mm, self.area = mm, area
        if area:
            name = f"ModernMath {area}"
        else:
            name = "ModernMath"
        self.name = name
        self.dir = Path(outdir) / name
        self.notes = OrderedDict()
        self.bases = {}
        self.stubs = OrderedDict()       # stem -> set of labels referenced
        self.cited = defaultdict(list)   # key -> [(note key, where)]
        self.figures = set()
        self.stub_mode = False
        self.plan()

    # Which notes the vault holds ----------------------------------------------
    def plan(self):
        mm = self.mm
        own = [s for s in mm.stems if s != layout.FRONT and not layout.is_intro(s)
               and (self.area is None or area_code(layout.part_of(s)) == self.area)]
        self.own = own
        codes = set()
        for s in own:
            c = mm.codes[s]
            for code in [c["primary"]] + c["secondary"]:
                codes.update(mm.ancestors(code))
        if self.area:
            codes.add(self.area)
        else:
            for slug, _, _ in layout.PARTS:
                codes.add(area_code(slug))
        self.codes = codes
        self.add(Note("root", "", "ModernMath"))
        self.add(Note("guide", "", "How to use this vault"))
        for code in sorted(codes, key=lambda c: (c[:2], len(c.rstrip("x").replace("-XX", "")), c)):
            self.add(Note(("msc", code), self.class_folder(code), self.class_base(code)))
        for s in own:
            primary = mm.codes[s]["primary"]
            self.add(Note(("entry", s), self.class_folder(primary), safe_name(mm.title(s))))

    def area_folder(self, area):
        return safe_name(f"{area} {self.mm.class_plain(area)}")

    def class_folder(self, code):
        anc = self.mm.ancestors(code)
        parts = [self.area_folder(anc[0])] + anc[1:]
        return "/".join(parts)

    def class_base(self, code):
        if msc.AREA.fullmatch(code):
            return self.area_folder(code)
        return safe_name(f"{code} {self.mm.class_plain(code)}", 64)

    def add(self, note):
        self.notes[note.key] = note

    def basename_ok(self):
        seen = {}
        for n in list(self.notes.values()):
            low = n.base.lower()
            if low in seen:
                warn(f"{self.name}: two notes named {n.base}; renaming {n.path}")
                n.base = f"{n.base} ({n.key[1] if isinstance(n.key, tuple) else n.key})"
            seen[n.base.lower()] = n

    # Links --------------------------------------------------------------------
    def note_of_stem(self, stem):
        if stem == layout.FRONT:
            return "root"
        if layout.is_intro(stem):
            return ("msc", area_code(layout.part_of(stem)))
        return ("entry", stem)

    def wikilink(self, key, frag=None, text=None, current=None):
        note = self.notes[key]
        target = "" if key == current and frag else note.base
        target += frag or ""
        if text is None:
            return f"[[{target}]]"
        if any(x in text for x in ("|", "[[", "]]")) or ("[" in text and "]" in text):
            href = urllib.parse.quote(f"{note.base}.md") if target.split("#")[0] else ""
            if frag:
                href += "#" + urllib.parse.quote(frag[1:])
            return f"[{text}]({href})"
        if text == target:
            return f"[[{target}]]"
        return f"[[{target}|{text}]]"

    def class_link(self, code, text=None):
        if ("msc", code) in self.notes:
            return self.wikilink(("msc", code), text=text or f"{code} {self.mm.class_markdown(code)}")
        return f"[{text or code + ' ' + self.mm.class_markdown(code)}]({SITE}/msc/{code}/)"

    def stub_base(self, stem):
        return safe_name(self.mm.title(stem))

    def entry_link(self, stem, frag=None, text=None, label=None, current=None, block=False):
        """A link to a page of ModernMath, or to a place in it (frag). In an area vault, a
        page of another area becomes a stub; block says that the place is a statement,
        which the stub then reproduces. label is the place's anchor on modernmath.com."""
        key = self.note_of_stem(stem)
        if key in self.notes:
            return self.wikilink(key, frag, text, current)
        if key[0] == "entry" and self.area:
            if not self.stub_mode:
                self.stubs.setdefault(stem, set())
                if block and label:
                    self.stubs[stem].add(label)
            reproduced = (not block) or label in self.stubs.get(stem, ())
            if stem in self.stubs and reproduced:
                skey = ("ext", stem)
                base = self.stub_base(stem)
                keep = frag if (block and label in self.stubs[stem]) else None
                if skey in self.notes:
                    return self.wikilink(skey, keep, text, current)
                t = base + (keep or "")
                return f"[[{t}|{text}]]" if text and text != base else f"[[{t}]]"
        url = self.mm.url(stem) if stem != layout.FRONT else SITE + "/"
        if label:
            url += "#" + label
        return f"[{text or self.mm.title(stem)}]({url})"

    def anchor_link(self, label, text, ctx):
        a = self.mm.anchors.get(label)
        if a is None:
            warn(f"{ctx['stem']}: no target for reference {label}")
            return text or label
        shown = " ".join(text.split()) if text else a.text   # a link stays on one line
        frag = a.frag
        if a.kind == "page":
            frag = None
            if not text:
                shown = None if self.note_of_stem(a.stem) in self.notes else a.text
        key = self.note_of_stem(a.stem)
        if key in self.notes and shown is None:
            return self.wikilink(key, None, None, ctx.get("key"))
        lab = label if a.kind in ("statement", "proof", "figure", "table", "section") else None
        return self.entry_link(a.stem, frag, shown, label=lab, current=ctx.get("key"),
                               block=a.kind == "statement")

    def cite(self, keys, role, ctx):
        out = []
        for k in [x.strip() for x in keys.split(",") if x.strip()]:
            w = self.mm.bib.get(k)
            if not w:
                warn(f"{ctx['stem']}: citation of {k}, which is in no .bib file")
                out.append(k)
                continue
            self.cited[k].append((ctx.get("key"), ctx.get("where")))
            text = w.short if role != "cite:t" else f"{w.who} ({w.ylabel})"
            out.append(f"[[{k}|{text}]]")
        s = "; ".join(out)
        return f"({s})" if role == "cite:p" else s

    def inline(self, text, ctx, heading=False):
        # MyST has no wikilinks: a double bracket is maths ($k[[x]]$). An empty group
        # keeps it from reading as a link, and changes nothing in the formula.
        text = text.replace("[[", "[{}[").replace("]]", "]{}]")
        text = tidy_inline_math(text, escape=not heading)

        def role(m):
            r, arg = m.group("role"), m.group("arg").strip()
            if r.startswith("cite"):
                return self.cite(arg, r, ctx)
            mm = re.fullmatch(r"(.*?)\s*<([^>]+)>", arg)
            shown, label = (mm.group(1), mm.group(2)) if mm else (None, arg)
            return self.anchor_link(label, shown, ctx)

        text = ROLE.sub(role, text)
        text = MDLINK.sub(lambda m: self.anchor_link(m.group("label"), m.group("text") or None, ctx), text)
        return text

    # Rendering MyST -----------------------------------------------------------
    def render(self, blocks, ctx, shift=0, skip_h1=True):
        out, para = [], []

        def flush():
            # A paragraph at a time: a link or a role can run over a line break.
            if para:
                out.extend(unwrap(self.inline("\n".join(para), ctx).split("\n")))
                para.clear()

        for b in blocks:
            if b["t"] == "line" and "eq" not in b and not b["text"].startswith("%"):
                para.append(b["text"])
                continue
            flush()
            if b["t"] == "line":
                out.extend(self.render_line(b, ctx))
            elif b["t"] == "h":
                if b["level"] == 1 and skip_h1:
                    continue
                level = min(6, b["level"] + shift)
                out.append("#" * level + " " + self.inline(b["text"], ctx, heading=True))
            elif b["t"] == "dir":
                out.extend(self.render_directive(b, ctx, shift))
        flush()
        return out

    def render_line(self, b, ctx):
        line = b["text"]
        if line.startswith("%"):
            return []
        if "eq" in b:
            label, k, own = b["eq"]
            pre = EQ_CLOSE.match(line).group("pre")
            lines = [self.inline(pre, ctx) + f" \\tag{{{k}}} $$" if pre.strip() else f"\\tag{{{k}}}", ]
            if not pre.strip():
                lines.append("$$")
            if own:
                lines += ["", "^" + block_id(label), ""]
            return lines
        return [self.inline(line, ctx)]

    def statement_links(self, s, ctx):
        mm, parts = self.mm, []
        label = s["label"]
        d = mm.src["deps"].get(label, {"statement": [], "proof": []})
        # The merged deps list drops a proof use also present in the statement.
        roles = defaultdict(list)
        for u in d["statement"]:
            roles[u].append("statement")
        for i, proof in enumerate(mm.proofs_by_target[label], 1):
            for u in proof["uses"]:
                roles[u].append(f"proof {i}")
        groups = defaultdict(list)
        for u, where in roles.items():
            if u in mm.stmt:
                groups[" and ".join(where)].append(self.anchor_link(u.replace(":", "-", 1), None, ctx))
        for where, links in groups.items():
            parts.append(f"**Uses in {where}** " + ", ".join(links))
        users = mm.order_labels(mm.users.get(label, []))
        if users:
            parts.append("**Used by** " + ", ".join(self.anchor_link(u.replace(":", "-", 1), None, ctx) for u in users))
        p = mm.src["proved_in"].get(label)
        if p is not None and p != s["section"]:
            mylabel = label.replace(":", "-", 1)
            where = mm.sec_file.get(p)
            if "proof-" + mylabel in mm.anchors and where:
                parts.append("**Proof** in " + self.anchor_link("proof-" + mylabel, plain(mm.h1(where)), ctx))
        links = mm.formal.links.get(label, [])
        if links:
            items = []
            for l in links:
                src = mm.formal.sources[l["source"]]
                # decl_url: the documentation, or the source of a library without
                # documentation pages, such as ModernMath's own code.
                decls = ", ".join(f"[`{x}`]({mm.formal.decl_url(l['source'], x)})" for x in l["decls"])
                warning = ", does not certify the result" if l["source"] == "paperformalizer" else ""
                items.append(f"{src['name']} {decls} ({l['match']}{warning})")
            parts.append("**Lean links** " + "; ".join(items))
        flag = mm.flags.get(label)
        if flag:
            parts.insert(0, f"**Flag** {STATUS_WORD[flag]}")
        return ("↳ " + " · ".join(parts)) if parts else None

    def render_directive(self, b, ctx, shift):
        name, mm = b["name"], self.mm
        if name in ("toctree", "bibliography", "image", "list-table"):
            return []
        if name == "figure":
            label = b["opts"].get("name", "")
            img = Path(b["arg"]).name
            self.figures.add(img)
            f = mm.figures.get(label.replace("-", ":", 1))
            caption = " ".join(self.render(b["body"], dict(ctx, where=None))).strip()
            num = f"Figure {f['num']}." if f else "Figure."
            return ["", f"![[{img}]]", f"*{num}* {caption}".rstrip(), "", "^" + block_id(label) if label else "", ""]
        if name == "table":
            label = b["opts"].get("name", "")
            a = mm.anchors.get(label)
            cap = self.inline(b["arg"], ctx)
            lines = ["", f"**{a.text if a else 'Table'}.** {cap}", ""] + self.render(b["body"], ctx)
            if label:
                lines += ["", "^" + block_id(label)]
            return lines + [""]
        if not name.startswith("prf:"):
            warn(f"{ctx['stem']}: directive {name} left as it is")
            return [f"```{name}"] + [x if isinstance(x, str) else x.get("text", "") for x in b["body"]] + ["```"]
        kind = name.split(":", 1)[1]
        current = ctx.get("key")
        if kind == "proof":
            target = b.get("proof_of")
            s = mm.stmt.get(target) if target else None
            bid = "proof-" + block_id(target.replace(":", "-", 1)) if target else None
            if s and s["file"] == ctx["stem"] and b.get("proof_follows"):
                title = "Proof"
            elif s:
                title = "Proof of " + self.anchor_link(target.replace(":", "-", 1), None, ctx)
                if s["title"]:
                    title += f" ({self.inline(mm_title_of(mm, target, s), ctx)})"
            else:
                title = "Proof"
            fold = "+"
            inner = dict(ctx, where=("proof", target))
            body = self.render(b["body"], inner, shift)
            head = f"> [!proof]{fold} {title}"
            links = None
        else:
            label = b["opts"].get("label")
            s = mm.stmt_myst.get(label) if label else None
            bid = block_id(label) if label else None
            kname = KIND_NAME.get(kind, kind.capitalize())
            title = f"{kname} {s['num']}" if s else kname
            if b["arg"]:
                title += f" ({self.inline(b['arg'], ctx)})"
            flag = mm.flags.get(s["label"]) if s else None
            meta = f"|{flag}" if flag else ""
            inner = dict(ctx, where=("statement", s["label"]) if s else None)
            body = self.render(b["body"], inner, shift)
            head = f"> [!{kind}{meta}] {title}"
            links = self.statement_links(s, inner) if s else None
        while body and not body[0].strip():
            body.pop(0)
        while body and not body[-1].strip():
            body.pop()
        if links:
            body += ["", links]
        out = ["", head] + [("> " + x) if x.strip() else ">" for x in body]
        if bid:
            out += ["", "^" + bid]
        return out + [""]

    # Notes ----------------------------------------------------------------------
    def place_line(self, stem):
        mm = self.mm
        c = mm.codes[stem]
        path = ["[[ModernMath]]"] + [self.class_link(code) for code in mm.ancestors(c["primary"])]
        line = "**MSC2020** " + " › ".join(path) + " (primary)"
        if c["secondary"]:
            line += " · **secondary** " + ", ".join(self.class_link(code) for code in c["secondary"])
        return line

    def entry_note(self, stem):
        mm = self.mm
        key = ("entry", stem)
        c = mm.codes[stem]
        e = mm.entry[stem]
        sts = [s for s in mm.src["statements"] if s["file"] == stem]
        flags = [mm.flags.get(s["label"]) for s in sts if s["kind"] in RESULT_KINDS]
        title = mm.title(stem)
        aliases = [stem.split("/", 1)[1]]
        if safe_name(title) != title:
            aliases.insert(0, title)
        tags = ["modernmath/page", "msc/" + tag_path(c["primary"])]
        tags += ["msc-secondary/" + tag_path(x) for x in c["secondary"]]
        fm = OrderedDict(
            type="page", title=title, aliases=aliases,
            area=self.area_folder(area_code(layout.part_of(stem))),
            msc_primary=c["primary"], msc_secondary=c["secondary"],
            page=e["page"], statements=len(sts),
            results_certified=flags.count("certified"), results_published=flags.count("published"),
            results_preprint=flags.count("preprint"),
            url=mm.url(stem), latex_url=mm.latex_url(stem), source=mm.source_url(stem),
            tags=tags, cssclasses=["modernmath-page"])
        ctx = dict(stem=stem, key=key, where=None)
        lines = [frontmatter(fm), "", "# " + self.inline(mm.h1(stem), ctx), "",
                 f"**Page {e['page']}** · " + self.place_line(stem),
                 f"**On modernmath.com** [MyST version]({mm.url(stem)}) · [LaTeX version]({mm.latex_url(stem)})"
                 f" · [source]({mm.source_url(stem)}) · [atlas]({SITE}/atlas/#entry={stem})"]
        if c["note"]:
            lines.append(f"**Note on the codes** {c['note']}")
        lines.append("")
        lines += self.render(mm.docs[stem], ctx)
        lines += ["", "## Connections in ModernMath", ""]
        conn = [("Rests on", mm.rests_on.get(stem, ())), ("Used by", mm.used_by.get(stem, ())),
                ("Proofs of its results in", mm.proofs_in.get(stem, ())),
                ("Holds the proofs of results of", mm.proves_for.get(stem, ()))]
        for name, stems in conn:
            stems = [s for s in mm.order(stems) if s != stem]
            if stems:
                lines.append(f"- **{name}** " + ", ".join(self.entry_link(s, current=key) for s in stems))
        keys = list(dict.fromkeys(k for k, v in self.cited.items() for (n, _) in v if n == key))
        if keys:
            keys.sort(key=lambda k: (mm.bib[k].who, mm.bib[k].year))
            lines.append("- **Cites** " + ", ".join(f"[[{k}|{mm.bib[k].short}]]" for k in keys))
        return "\n".join(lines).rstrip() + "\n"

    def stub_note(self, stem):
        mm = self.mm
        key = ("ext", stem)
        c = mm.codes[stem]
        ctx = dict(stem=stem, key=key, where=None)
        area = area_code(layout.part_of(stem))
        fm = OrderedDict(type="external-page", title=mm.title(stem), page=mm.entry[stem]["page"], area=self.area_folder(area),
                         msc_primary=c["primary"], msc_secondary=c["secondary"], url=mm.url(stem),
                         tags=["modernmath/external"])
        lines = [frontmatter(fm), "", "# " + self.inline(mm.h1(stem), ctx), "",
                 f"> [!info] Elsewhere in ModernMath",
                 f"> This page belongs to the area {area} {mm.class_markdown(area)}, which has a vault of its own. "
                 f"Read it on [modernmath.com]({mm.url(stem)}) or in the vault *ModernMath {area}*. "
                 f"Below are the statements on it that this vault refers to.", "",
                 self.place_line(stem), ""]
        wanted = self.stubs.get(stem, set())

        def pick(blocks):
            for b in blocks:
                if b["t"] == "dir" and b["name"].startswith("prf:") and b["name"] != "prf:proof":
                    if b["opts"].get("label") in wanted:
                        lines.extend(self.render_directive(b, ctx, 0))
        pick(mm.docs[stem])
        return "\n".join(lines).rstrip() + "\n"

    def class_note(self, code):
        mm = self.mm
        key = ("msc", code)
        n = mm.nodes[code]
        kind = n["kind"]
        anc = mm.ancestors(code)
        primary = [s for s in self.own if mm.codes[s]["primary"] == code]
        secondary = [s for s in self.own if code in mm.codes[s]["secondary"]]
        below = [s for s in self.own if code in mm.ancestors(mm.codes[s]["primary"])]
        fm = OrderedDict(type="msc-class", msc=code, kind=kind, title=f"{code} {mm.class_plain(code)}",
                         parent=n["parent"] if n["parent"] != msc.ROOT else None,
                         aliases=[code, f"{code} {mm.class_plain(code)}"],
                         pages_below=len(below), url=f"{SITE}/msc/{code}/",
                         tags=["modernmath/msc-class", "msc/" + tag_path(code)],
                         licence="MSC2020 © Mathematical Reviews and zbMATH, CC BY-NC-SA 4.0")
        ctx = dict(stem=None, key=key, where=None)
        lines = [frontmatter(fm), "", f"# {code} {mm.class_markdown(code)}", ""]
        path = ["[[ModernMath]]"] + [self.class_link(a) for a in anc[:-1]] + [code]
        lines.append(f"**{kind.capitalize()} of MSC2020** " + " › ".join(path) +
                     f" · [on modernmath.com]({SITE}/msc/{code}/)" +
                     (f" · [in the atlas]({SITE}/atlas/#msc={code})" if below or secondary else ""))
        notes = msc.notes(code, {"text": n["text"], "description": n["description"]}) if n.get("text") else []
        for note in notes:
            lines.append(f"**MSC2020 note** {self.linkify_codes(note.replace(chr(92) + '{', '{').replace(chr(92) + '}', '}'))}")
        lines.append("")
        if kind == "area":
            slug = next((s for s, _, _ in layout.PARTS if area_code(s) == code), None)
            stem = f"{slug}/00-about" if slug else None
            if stem and stem in mm.docs and (self.area is None or self.area == code):
                ictx = dict(stem=stem, key=key, where=None)
                lines += ["## About this area", ""] + self.render(mm.docs[stem], ictx, shift=1) + [""]
            elif stem and stem in mm.docs:
                lines += [f"This area has pages of its own: see the vault *ModernMath {code}* or "
                          f"[modernmath.com]({mm.url(stem)}).", ""]
        if primary:
            lines += ["## Pages placed here", ""]
            lines += [f"- {self.wikilink(('entry', s))}" for s in primary] + [""]
        if secondary:
            lines += [f"## Pages with {code} as a secondary code", ""]
            lines += [f"- {self.wikilink(('entry', s))} (placed under {self.class_link(mm.codes[s]['primary'], mm.codes[s]['primary'])})"
                      for s in secondary] + [""]
        kids = mm.children.get(code, [])
        if kids:
            label = {"area": "Sub-areas", "sub-area": "Subjects"}.get(kind, "Classes")
            lines += [f"## {label}", ""]
            held = [k for k in kids if ("msc", k) in self.notes]
            for k in held:
                cnt = sum(1 for s in self.own if k in mm.ancestors(mm.codes[s]["primary"]))
                sec = sum(1 for s in self.own if any(k in mm.ancestors(x) for x in mm.codes[s]["secondary"]))
                info = []
                if cnt:
                    info.append(f"{cnt} page{'' if cnt == 1 else 's'}")
                if sec:
                    info.append(f"secondary code of {sec}")
                lines.append(f"- {self.class_link(k)}" + (f" — {', '.join(info)}" if info else ""))
            rest = [k for k in kids if k not in held]
            if rest:
                lines += ["", f"> [!msc]- Other {label.lower()} of {code} in MSC2020 ({len(rest)}), with no pages yet"]
                lines += [f"> - [{k}]({SITE}/msc/{k}/) {mm.class_markdown(k)}" for k in rest]
            lines.append("")
        out_x = [x for x in mm.crossref if x["source"] == code]
        in_x = [x for x in mm.crossref if x["target"] == code and ("msc", x["source"]) in self.notes]
        if out_x or in_x:
            lines += ["## Cross-references in MSC2020", ""]
            for x in out_x:
                what = x["type"] if x["type"] != "for ... see" else f"for {x['scope']}, see"
                if x["qualifier"] and x["type"] == "for ... see":
                    what += f" {x['qualifier']}"
                lines.append(f"- {what} → {self.class_link(x['target'])}")
            for x in in_x:
                lines.append(f"- ← {self.class_link(x['source'])} ({x['type'] if x['type'] != 'for ... see' else 'for ' + x['scope'] + ', see'})")
            lines.append("")
        return "\n".join(lines).rstrip() + "\n"

    def linkify_codes(self, text):
        return msc.CODE.sub(lambda m: self.class_link(m.group(), m.group()) if (m.group() in self.mm.nodes) else m.group(), text)

    def reference_note(self, key):
        mm = self.mm
        w = mm.bib[key]
        r = w.rec
        fm = OrderedDict(type="reference", key=key, bibtype=r["type"], status=w.status,
                         title=w.title_plain, authors=[p[0] for p in w.people], year=w.year,
                         doi=r.get("doi"), aliases=[w.short], bibfile=r["file"],
                         tags=["modernmath/reference", f"reference/{w.status}"])
        lines = [frontmatter(fm), "", f"# {w.short}", "", w.citation(), ""]
        if key in result_status.REFERENCE_WORKS:
            lines += ["> [!preprint] A work of reference that is only online: the results that cite it and no published work are flagged *only in preprints*.", ""]
        elif w.status == "preprint":
            lines += ["> [!preprint] A preprint or manuscript: the results that rest on it are flagged *only in preprints*.", ""]
        uses = defaultdict(list)
        for note_key, where in self.cited[key]:
            if note_key is None or note_key not in self.notes:
                continue
            if where and where[1]:
                lab = where[1].replace(":", "-", 1)
                lab = ("proof-" + lab) if where[0] == "proof" else lab
            else:
                lab = None
            if lab not in uses[note_key]:
                uses[note_key].append(lab)
        if uses:
            lines += ["## Cited in", ""]
            for note_key, labs in uses.items():
                note = self.notes[note_key]
                spots = [l for l in labs if l]
                txt = self.wikilink(note_key)
                if spots:
                    shown = []
                    for l in spots:
                        a = mm.anchors.get(l)
                        if a:
                            shown.append(self.wikilink(note_key, a.frag, a.text))
                    txt += ": " + ", ".join(shown)
                lines.append(f"- {txt}")
        return "\n".join(lines).rstrip() + "\n"

    def root_note(self):
        mm = self.mm
        ctx = dict(stem=layout.FRONT, key="root", where=None)
        # The alias "index" makes this note the front page when the vault is published
        # with Quartz (tools/obsidian/quartz/); Obsidian ignores it.
        fm = OrderedDict(type="root", title="ModernMath" + (f" — {self.area}" if self.area else ""),
                         aliases=["index"], url=SITE + "/", tags=["modernmath/root"],
                         cssclasses=["modernmath-root"])
        lines = [frontmatter(fm), ""]
        if self.area:
            lines += [f"# ModernMath — {self.area} {mm.class_markdown(self.area)}", "",
                      f"*A vault of the area {self.area} of [ModernMath]({SITE}/), a living, hypertextual "
                      f"encyclopaedia of modern mathematics arranged in the tree of MSC2020. Editor: "
                      f"[LogicArtificialis](https://logicartificialis.org).*", "",
                      f"> [!tip] Start here\n> Read [[How to use this vault]], open the area note "
                      f"{self.class_link(self.area)}, or open the graph view.", ""]
        else:
            body = []
            for b in mm.docs[layout.FRONT]:
                if b["t"] == "line" and b["text"].strip() == "% areas-of-modernmath":
                    body.append(dict(t="raw", lines=self.area_list()))
                else:
                    body.append(b)
            lines += ["# ModernMath", ""]
            lines += ["> [!tip] This vault\n> Every page of ModernMath, in the tree of MSC2020. "
                      "Read [[How to use this vault]] first.", ""]
            run = []
            for b in body + [dict(t="raw", lines=[])]:
                if b.get("t") == "raw":
                    lines += self.render(run, ctx) + b["lines"]
                    run = []
                else:
                    run.append(b)
        lines += ["", f"## Map of {'the area' if self.area else 'ModernMath'}", ""] + self.tree_map()
        return "\n".join(lines).rstrip() + "\n"

    def area_list(self):
        out = [""]
        for slug, title, _ in layout.PARTS:
            code = area_code(slug)
            out.append(f"- {self.class_link(code)}")
        return out + [""]

    def tree_map(self):
        """The tree, from the areas down to the pages: the text version of the map."""
        mm, out = self.mm, []
        areas = [area_code(s) for s, _, _ in layout.PARTS]
        if self.area:
            areas = [self.area]
        for a in areas:
            mine = [s for s in self.own if area_code(layout.part_of(s)) == a]
            if not mine:
                continue
            out.append(f"- {self.class_link(a)}")
            subs = list(OrderedDict.fromkeys(mm.ancestors(mm.codes[s]["primary"])[1] for s in mine))
            for sub in sorted(subs):
                out.append(f"    - {self.class_link(sub)}")
                subjects = list(OrderedDict.fromkeys(mm.codes[s]["primary"] for s in mine
                                                     if mm.ancestors(mm.codes[s]["primary"])[1] == sub))
                for subj in sorted(subjects):
                    out.append(f"        - {self.class_link(subj)}")
                    for s in mine:
                        if mm.codes[s]["primary"] == subj:
                            out.append(f"            - {self.wikilink(('entry', s))}")
        return out + [""]

    def guide_note(self):
        mm = self.mm
        n_entries = len(self.own)
        n_classes = sum(1 for k in self.notes if isinstance(k, tuple) and k[0] == "msc")
        scope = f"the area {self.area}" if self.area else "the whole of ModernMath"
        lines = [frontmatter(OrderedDict(type="guide", tags=["modernmath/guide"])), "",
                 "# How to use this vault", "",
                 f"This vault holds {scope}: {n_entries} pages, {n_classes} classes of MSC2020, and "
                 f"{len(self.cited)} works cited. It was generated from the repository "
                 f"[eulogica/modernmath]({REPO}) by `tools/obsidian/make_vaults.py`. "
                 "Keep your annotations separate. Generate updates in a fresh folder and compare "
                 "them with your copy before importing changes.", "",
                 "## The tree", "",
                 "The folders follow the tree of [[ModernMath]]: areas of MSC2020 (`46-XX`), sub-areas "
                 "(`46Bxx`), and subjects (`46B20`), each with a note of its own (its title, the notes and "
                 "cross-references of MSC2020, its children, and its pages). Each page lies in the folder "
                 "of the subject of its primary code; its secondary codes link to the notes of their "
                 "classes, which list it under *Pages with … as a secondary code*.", "",
                 "The tag pane shows the same tree with counts: `#msc/46-XX/46Bxx/46B20` marks the primary "
                 "code of a page, `#msc-secondary/…` its secondary codes, and every class note carries "
                 "the tag of its own class.", "",
                 "## Pages", "",
                 "Each page of ModernMath has a note, which opens with its label (such as *Page "
                 "18A05.1*: the primary code and the number of the page under it) and reproduces it: its "
                 "statements are callouts, numbered as in the "
                 "LaTeX version, with the block id of their label (`[[Title#^thm-milman-pettis]]`). Each "
                 "statement ends with a line ↳ giving its flag, what it uses, what uses it, where its proof "
                 "is, and its formalisations. The flags of the results:", "",
                 "- **certified**: a proof assistant certifies it (a declaration of a formal library such "
                 "as Mathlib proves it, as stated or in greater generality);",
                 "- **published**: it has appeared in a journal or a book, but is not certified;",
                 "- **only in preprints**: it has so far appeared only in preprints or manuscripts.", "",
                 "The callout of a result is edged in full green, light green, or orange by the snippet "
                 "`modernmath.css` (Settings → Appearance → CSS snippets). References to statements, "
                 "sections, figures, and equations are links to their blocks; citations link to the notes "
                 "in `References/`, which list where each work is cited. Under *Connections in ModernMath*, "
                 "at the end of each page, are the pages it rests on and those that use it (from the "
                 "\\uses lists of the LaTeX version), where the proofs of its results are, and what it cites.", ""]
        if self.area:
            lines += ["Pages of other areas that this vault refers to are short notes in "
                      "`Elsewhere in ModernMath/`, holding the statements referred to and a link to the "
                      "page on modernmath.com; each area has a vault of its own.", ""]
        lines += ["## Graph view", "",
                  "In the graph view, pages are coloured by area, the notes of classes of MSC2020 are dark, "
                  "references grey" + (", and pages of other areas pale" if self.area else "") +
                  " (Graph view → Groups). Useful filters: `tag:#modernmath/page` for the graph of pages "
                  "alone, `-path:References` to hide the bibliography, `tag:#msc/46-XX` for one area. "
                  "The local graph of a note shows its neighbourhood.", "",
                  f"The note of each page, and that of each class with pages, also links to its place in the "
                  f"[atlas of ModernMath]({SITE}/atlas/), which draws every statement on one map, farther "
                  "from the centre the more of what it rests on remains to be formalised.", "",
                  "## Tables", "",
                  "`ModernMath pages.base` lists the pages with their codes and the counts of their "
                  "results by flag, grouped by area or by primary code; `References.base` lists the works "
                  "cited (Obsidian 1.9 or later, with the Bases core plugin on).", "",
                  "## Sources and licences", "",
                  f"The pages are those of [ModernMath]({SITE}/) (editor: LogicArtificialis); each note "
                  "links to its page on both sites and to its source file. Their text and figures are "
                  f"under [{layout.LICENCE}]({layout.LICENCE_URL}). The classes, titles, and "
                  "notes of MSC2020 are © 2020 Mathematical Reviews and zbMATH, published under "
                  "[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).", ""]
        return "\n".join(lines).rstrip() + "\n"

    # Writing ----------------------------------------------------------------------
    def build(self):
        mm = self.mm
        self.basename_ok()
        # The pages and the class notes first: they decide which stubs and works are needed.
        for key, note in self.notes.items():
            if isinstance(key, tuple) and key[0] == "entry":
                note.text = self.entry_note(key[1])
        for key, note in self.notes.items():
            if isinstance(key, tuple) and key[0] == "msc":
                note.text = self.class_note(key[1])
        self.notes["root"].text = self.root_note()
        if self.area:
            self.stub_mode = True
            for stem in list(self.stubs):
                self.add(Note(("ext", stem), "Elsewhere in ModernMath", self.stub_base(stem)))
            for stem in list(self.stubs):
                self.notes[("ext", stem)].text = self.stub_note(stem)
        for k in sorted(self.cited):
            self.add(Note(("ref", k), "References", k))
        self.basename_ok()
        for k in sorted(self.cited):
            self.notes[("ref", k)].text = self.reference_note(k)
        self.notes["guide"].text = self.guide_note()
        self.dir.mkdir(parents=True, exist_ok=False)
        for note in self.notes.values():
            path = self.dir / note.path
            if ".." in path.relative_to(self.dir).parts:
                raise ValueError(f"Unsafe note path {note.path}")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(re.sub(r"\n{3,}", "\n\n", note.text), encoding="utf-8", newline="\n")
        figdir = self.dir / "Figures"
        for img in sorted(self.figures):
            if Path(img).name != img or img in (".", ".."):
                raise ValueError(f"Unsafe figure name {img}")
            src = ROOT / "figures" / img
            if src.exists():
                figdir.mkdir(exist_ok=True)
                shutil.copy(src, figdir / img)
            else:
                warn(f"{self.name}: figure {img} not found")
        self.write_bases()
        self.write_settings()
        return self

    def write_bases(self):
        entries = """filters:
  and:
    - file.hasTag("modernmath/page")
views:
  - type: table
    name: Pages by area
    groupBy:
      property: note.area
      direction: ASC
    order:
      - file.name
      - note.page
      - note.msc_primary
      - note.msc_secondary
      - note.statements
      - note.results_certified
      - note.results_published
      - note.results_preprint
  - type: table
    name: Pages by primary code
    groupBy:
      property: note.msc_primary
      direction: ASC
    order:
      - file.name
      - note.page
      - note.msc_secondary
      - note.statements
      - note.results_preprint
  - type: cards
    name: Cards
    order:
      - file.name
      - note.msc_primary
      - note.area
"""
        refs = """filters:
  and:
    - file.hasTag("modernmath/reference")
views:
  - type: table
    name: Works cited
    order:
      - file.name
      - note.authors
      - note.year
      - note.title
      - note.bibtype
      - note.status
      - file.backlinks
  - type: table
    name: Preprints
    filters:
      and:
        - 'note.status == "preprint"'
    order:
      - file.name
      - note.authors
      - note.year
      - note.title
"""
        (self.dir / "ModernMath pages.base").write_text(entries, encoding="utf-8", newline="\n")
        (self.dir / "References.base").write_text(refs, encoding="utf-8", newline="\n")

    def write_settings(self):
        ob = self.dir / ".obsidian"
        (ob / "snippets").mkdir(parents=True, exist_ok=True)

        def rgb(h):
            return int(h.lstrip("#"), 16)

        groups = [{"query": "tag:#modernmath/msc-class", "color": {"a": 1, "rgb": rgb(CLASS_COLOUR)}},
                  {"query": "path:References", "color": {"a": 1, "rgb": rgb(REF_COLOUR)}},
                  {"query": "tag:#modernmath/external", "color": {"a": 1, "rgb": rgb(EXT_COLOUR)}}]
        for i, (slug, _, _) in enumerate(layout.PARTS):
            code = area_code(slug)
            if ("msc", code) in self.notes:
                groups.append({"query": f'path:"{self.area_folder(code)}"',
                               "color": {"a": 1, "rgb": rgb(AREA_COLOURS[i % len(AREA_COLOURS)])}})
        graph = {"collapse-filter": False, "search": "", "showTags": False, "showAttachments": False,
                 "hideUnresolved": True, "showOrphans": True, "collapse-color-groups": False,
                 "colorGroups": groups, "collapse-display": True, "showArrow": True,
                 "textFadeMultiplier": -1, "nodeSizeMultiplier": 1.1, "lineSizeMultiplier": 0.6,
                 "collapse-forces": True, "centerStrength": 0.5, "repelStrength": 12,
                 "linkStrength": 1, "linkDistance": 180}
        app = {"showInlineTitle": False, "useMarkdownLinks": False, "newLinkFormat": "shortest",
               "alwaysUpdateLinks": True, "showUnsupportedFiles": False,
               "userIgnoreFilters": [], "readableLineLength": True}
        appearance = {"enabledCssSnippets": ["modernmath"]}
        bookmarks = {"items": [{"type": "file", "path": "ModernMath.md", "title": "ModernMath"},
                               {"type": "file", "path": "How to use this vault.md", "title": "How to use this vault"},
                               {"type": "file", "path": "ModernMath pages.base", "title": "Pages (table)"}]}
        for name, data in (("graph.json", graph), ("app.json", app), ("appearance.json", appearance),
                           ("bookmarks.json", bookmarks)):
            (ob / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                                   encoding="utf-8", newline="\n")
        (ob / "snippets" / "modernmath.css").write_text(CSS, encoding="utf-8", newline="\n")


def mm_title_of(mm, label, s):
    """The title of a statement as written in its MyST twin (with maths)."""
    stem = s["file"]
    mylabel = label.replace(":", "-", 1)

    def find(blocks):
        for b in blocks:
            if b["t"] == "dir":
                if b["opts"].get("label") == mylabel:
                    return b["arg"]
                if isinstance(b["body"], list) and b["body"] and isinstance(b["body"][0], dict):
                    r = find(b["body"])
                    if r:
                        return r
        return None
    return find(mm.docs.get(stem, [])) or s["title"]


CSS = """/* ModernMath: statements as callouts, edged by the flags of the results.
   Full green: certified by a proof assistant; light green: published; orange: only in preprints. */
.callout[data-callout="definition"] { --callout-color: 52, 101, 164; --callout-icon: lucide-book-open; }
.callout[data-callout="theorem"],
.callout[data-callout="proposition"],
.callout[data-callout="corollary"],
.callout[data-callout="lemma"],
.callout[data-callout="conjecture"] { --callout-color: 117, 80, 123; --callout-icon: lucide-sigma; }
.callout[data-callout="lemma"] { --callout-icon: lucide-puzzle; }
.callout[data-callout="corollary"] { --callout-icon: lucide-corner-down-right; }
.callout[data-callout="conjecture"] { --callout-icon: lucide-help-circle; }
.callout[data-callout="remark"] { --callout-color: 110, 110, 110; --callout-icon: lucide-message-square; }
.callout[data-callout="example"] { --callout-color: 47, 133, 90; --callout-icon: lucide-lightbulb; }
.callout[data-callout="proof"] { --callout-color: 120, 120, 120; --callout-icon: lucide-check-square; }
.callout[data-callout="msc"] { --callout-color: 59, 59, 88; --callout-icon: lucide-network; }
.callout[data-callout="preprint"] { --callout-color: 245, 124, 0; --callout-icon: lucide-file-clock; }
.callout[data-callout="proof"] { background: transparent; }

.callout[data-callout-metadata="certified"] { border-left: 6px solid #2e7d32; }
.callout[data-callout-metadata="published"] { border-left: 6px solid #9ccc65; }
.callout[data-callout-metadata="preprint"]  { border-left: 6px solid #f57c00; }
.callout[data-callout-metadata] > .callout-title::after {
  margin-left: auto; padding: 0 0.6em; border-radius: 1em; font-size: 0.72em;
  font-weight: 600; align-self: center; white-space: nowrap;
}
.callout[data-callout-metadata="certified"] > .callout-title::after { content: "certified"; background: #2e7d32; color: #fff; }
.callout[data-callout-metadata="published"] > .callout-title::after { content: "published"; background: #9ccc65; color: #1b3a0e; }
.callout[data-callout-metadata="preprint"]  > .callout-title::after { content: "preprint"; background: #f57c00; color: #1f1300; }
"""


MATH = re.compile(r"\$\$.*?\$\$|(?<![\\$])\$(?!\s)(?:[^$\n]|\n(?!\s*\n))+?(?<![\s\\])\$", re.S)


def math_spans(text):
    """The spans of code and maths, where Obsidian sees no links."""
    spans = [m.span() for m in re.finditer(r"`[^`\n]*`", text)]
    spans += [m.span() for m in MATH.finditer(re.sub(r"\[\[[^\]\n]*\]\]", lambda m: m.group().replace("$", " ")
                                                     if not m.group().startswith("[[$") else m.group(), text))]
    return spans


def check(vault):
    """Every wikilink resolves to a note or file, and every #^block and #heading exists."""
    names, blocks, heads = {}, defaultdict(set), defaultdict(set)
    for p in vault.dir.rglob("*"):
        if ".obsidian" in p.parts or not p.is_file():
            continue
        names.setdefault(p.stem.lower() if p.suffix == ".md" else p.name.lower(), []).append(p)
        if p.suffix == ".md":
            text = p.read_text(encoding="utf-8")
            for m in re.finditer(r"^\^([A-Za-z0-9-]+)\s*$", text, re.M):
                blocks[p.stem.lower()].add(m.group(1))
            for m in re.finditer(r"^#{1,6} (.*)$", text, re.M):
                heads[p.stem.lower()].add(heading_fragment(m.group(1)))
    bad = []
    for p in vault.dir.rglob("*.md"):
        text = p.read_text(encoding="utf-8")
        spans = math_spans(text)
        for m in re.finditer(r"!?\[\[([^\]|]+)(?:\|[^\]]*)?\]\]", text):
            if any(a <= m.start() < b for a, b in spans):
                continue
            if "\n" in m.group(0):
                bad.append((p.relative_to(vault.dir), m.group(0)[:40], "link over a line break"))
                continue
            target = m.group(1)
            name, _, frag = target.partition("#")
            name = name or p.stem
            key = name.lower()
            if key not in names:
                bad.append((p.relative_to(vault.dir), target, "no such note"))
                continue
            if frag.startswith("^"):
                if frag[1:] not in blocks[key]:
                    bad.append((p.relative_to(vault.dir), target, "no such block"))
            elif frag:
                if heading_fragment(frag) not in heads[key]:
                    bad.append((p.relative_to(vault.dir), target, "no such heading"))
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("outdir")
    ap.add_argument("--split", choices=["none", "area"], default="area",
                    help="none: one vault; area: also one vault per area (default)")
    ap.add_argument("--only", default="", help="comma-separated areas (46-XX,...) for --split area")
    args = ap.parse_args(argv)
    mm = ModernMath()
    out = Path(args.outdir)
    try:
        check_root(out)
        out.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=out, prefix=".vault-stage-") as stage:
            names = build_checked(mm, Path(stage), args)
            install_pages(out, Path(stage), names)
    except (OSError, ValueError) as exc:
        ap.error(str(exc))


def build_checked(mm, out, args):
    vaults = [Vault(mm, out).build()]
    if args.split == "area":
        only = [x.strip() for x in args.only.split(",") if x.strip()]
        for slug, _, _ in layout.PARTS:
            code = area_code(slug)
            if not only or code in only:
                vaults.append(Vault(mm, out, code).build())
    failures = 0
    for v in vaults:
        counts = defaultdict(int)
        for k in v.notes:
            counts[k[0] if isinstance(k, tuple) else k] += 1
        bad = check(v)
        failures += len(bad)
        print(f"{v.name}: {counts['entry']} pages, {counts['msc']} classes, {counts['ref']} references,"
              f" {counts.get('ext', 0)} stubs, {len(v.figures)} figures; {len(bad)} unresolved links")
        for b in bad[:15]:
            print("   ", *b)
    seen = set()
    for w in WARNINGS:
        if w not in seen:
            print("warning:", w)
            seen.add(w)
    if failures:
        raise ValueError(f"{failures} unresolved vault links. No outputs installed.")
    return [v.name for v in vaults]


if __name__ == "__main__":
    main()
