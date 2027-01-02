#!/usr/bin/env python3
"""Write roadmaps for Tau Ceti from the entries of ModernMath (LEAN-PLAN.md, "Exporting to
Tau Ceti as roadmaps").

A sub-area of MSC2020 that holds entries (a strand of its area's part.tex, such as 03Exx)
becomes a top-level roadmap, and each of its entries a sub-roadmap inside it, in the order
of part.tex, as TauCetiRoadmap nests them:

    <out>/<Roadmap>/README.md          the sub-area: its overview and the list of sub-roadmaps
    <out>/<Roadmap>/metadata.toml      its arXiv topic, and core = true
    <out>/<Roadmap>/<Entry>/README.md  an entry, laid out as Tau Ceti's README asks
    <out>/<Roadmap>/<Entry>/Suggested.lean

Each entry is turned into a roadmap as follows (the table in LEAN-PLAN.md):

  * the overview (**Summary.**) is the opening of the entry, with its headline results (the
    statements that no other statement of the entry uses), the roadmaps it builds on and
    its MSC2020 subjects (msc/entries.tsv);
  * ## Conventions are those of the introduction of the entry's area;
  * each subsection of the entry is a layer, in build order, and each of its definitions
    and results is a numbered section (### 2.3), with its statement and a *Needs:*
    paragraph read from the \\uses of the statement and of its proof. A remark stays in
    its layer as prose, and a section that uses it needs what the remark uses; an example
    is a section if a statement uses it, and otherwise a worked example. A subsection, or
    an entry as a whole, that a statement uses stands for what it holds (held): its
    layers with sections, its supplied statements and what its prose needs. Subsections
    that need each other are divided into layers in build order, and a subsection without
    sections opens the next layer (Plan.order, Plan.merge);
  * a definition or a result that Mathlib or Tau Ceti already formalises (formal/links/,
    match same, general or definition, with consistent pinned declaration evidence) is
    not a target: it is cited by its declaration, where it is needed, and listed in
    ## Exact supplier contracts; an external roadmap requirement is explicitly marked
    unresolved until that roadmap is included or a covering declaration contract is
    verified;
  * an entry without a section (its definitions and results are all supplied, or it has
    none) asks for no Lean code, and is left out: no roadmap is written for it, the
    report lists it under left_out, and the text of the others links to the entry
    instead (Library.nothing_to_formalise);
  * ## Scope and ownership, ## Provenance (the entry and each section's statement in
    ModernMath, kept secondary) and ## References (the works the roadmap cites);
  * Suggested.lean is the entry's statement file (formal/lean/ModernMath/Statements), with
    the ModernMath definitions it uses written in place, so that it imports only Mathlib
    and Tau Ceti, in the namespace TauCetiRoadmap.<Entry>.

The text is that of the MyST version of the entries, which is Markdown; references to
statements become section ids (§2.3, or <Entry> §2.3 for another entry), citations become
the keys of ## References. The roadmaps are written outside the sources, in _roadmaps/ by
default, which git ignores: they are read in full and proposed to Tau Ceti by a person
(LEAN-PLAN.md, "Proposing a roadmap"), never committed here. The report at the end lists
what the person must settle: needs of entries that are not in the export, layers that had
to be reordered, and the like.

Usage: python3 formal/tools/roadmap.py --list
       python3 formal/tools/roadmap.py 03Exx [--entries STEM ...] [--with-dependencies]
                                             [--strict] [--name NAME] [--out DIR]
                                             [--report JSON] [--tauceti-roadmap DIR]

Without --strict, --with-dependencies retains its same-sub-area scope and unresolved
external roadmaps are reported without failing a valid partial export. --strict checks
the transitive source graph across all sub-areas and rejects unresolved needs; combined
with --with-dependencies it exports the global closure, grouped by MSC2020 sub-area.
In both modes the written *Needs:* paragraphs are compared with the source graph
(coverage_problems), and with --tauceti-roadmap the names are checked against the ids of
a TauCetiRoadmap checkout.
Exit statuses: 0 for successful validation in the selected mode, 1 for validation
problems (written drafts are kept), 2 for usage or input/output errors.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "latex" / "tools"))
sys.path.insert(0, str(ROOT / "msc" / "tools"))
sys.path.insert(0, str(ROOT / "formal" / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "obsidian"))
import layout  # noqa: E402
import site_map  # noqa: E402
import formal  # noqa: E402
import msc  # noqa: E402
import make_vaults  # noqa: E402

OUT = ROOT / "_roadmaps"
LEAN = ROOT / "formal" / "lean"

# The arXiv class of each sub-area that holds entries: the class under which a paper
# proving the roadmap's main results would be listed (TauCetiRoadmap's README, "Give it
# an arXiv topic"). A new strand needs a line here; the tool stops without one.
TOPIC = {
    "03Bxx": "math.LO", "03Cxx": "math.LO", "03Dxx": "math.LO", "03Exx": "math.LO", "03Fxx": "math.LO",
    "03Gxx": "math.LO", "03Hxx": "math.LO",
    "05Axx": "math.CO", "05Bxx": "math.CO", "05Cxx": "math.CO", "05Dxx": "math.CO",
    "05Exx": "math.CO",
    "06Axx": "math.CO", "06Fxx": "math.RA",
    "06Bxx": "math.RA",
    "08Bxx": "math.RA",
    "11Axx": "math.NT", "11Bxx": "math.NT", "11Cxx": "math.NT", "11Exx": "math.NT", "11Fxx": "math.NT", "11Hxx": "math.NT",
    "11Lxx": "math.NT", "11Mxx": "math.NT", "11Nxx": "math.NT", "11Rxx": "math.NT",
    "12Dxx": "math.AC", "12Exx": "math.AC", "12Fxx": "math.AC", "12Jxx": "math.AC",
    "13Axx": "math.AC", "13Bxx": "math.AC", "13Cxx": "math.AC", "13Dxx": "math.AC",
    "13Exx": "math.AC", "13Fxx": "math.AC", "13Nxx": "math.AC",
    "14Axx": "math.AG", "14Hxx": "math.AG", "14Nxx": "math.AG",
    "15Axx": "math.RA", "15Bxx": "math.RA",
    "16Dxx": "math.RA", "16Exx": "math.RA", "16Hxx": "math.RA", "16Kxx": "math.RA", "16Nxx": "math.RA",
    "16Pxx": "math.RA", "16Sxx": "math.RA", "16Txx": "math.RA", "16Uxx": "math.RA", "16Wxx": "math.RA",
    "16Yxx": "math.RA",
    "17Bxx": "math.RA",
    "18Axx": "math.CT", "18Bxx": "math.CT", "18Cxx": "math.CT", "18Dxx": "math.CT",
    "18Exx": "math.CT", "18Fxx": "math.CT", "18Gxx": "math.CT", "18Mxx": "math.CT",
    "18Nxx": "math.CT",
    "19Axx": "math.KT",
    "20Axx": "math.GR", "20Bxx": "math.GR", "20Cxx": "math.RT", "20Dxx": "math.GR", "20Exx": "math.GR", "20Fxx": "math.GR",
    "20Gxx": "math.GR", "20Hxx": "math.GR",
    "20Jxx": "math.GR", "20Kxx": "math.GR",
    "22Axx": "math.GR", "22Bxx": "math.GR", "22Dxx": "math.GR", "22Fxx": "math.GR",
    "26Axx": "math.CA", "26Bxx": "math.CA", "26Exx": "math.CA",
    "28Axx": "math.FA",
    "28Bxx": "math.FA", "28Cxx": "math.FA", "28Dxx": "math.DS",
    "30Axx": "math.CV", "30Cxx": "math.CV", "30Dxx": "math.CV", "30Exx": "math.CV",
    "32Axx": "math.CV",
    "30Fxx": "math.CV",
    "31Bxx": "math.AP",
    "33Bxx": "math.CA",
    "34Axx": "math.CA", "34Cxx": "math.CA", "34Dxx": "math.CA",
    "35Bxx": "math.AP", "35Jxx": "math.AP", "35Kxx": "math.AP", "35Pxx": "math.AP",
    "37Axx": "math.DS", "37Bxx": "math.DS", "37Cxx": "math.DS", "37Dxx": "math.DS", "37Exx": "math.DS", "37Gxx": "math.DS",
    "37Jxx": "math.DS", "37Pxx": "math.DS",
    "40Axx": "math.CA",
    "41Axx": "math.CA",
    "39Axx": "math.CA",
    "42Axx": "math.CA", "42Cxx": "math.CA",
    "43Axx": "math.FA",
    "44Axx": "math.CA",
    "46Axx": "math.FA", "46Bxx": "math.FA", "46Cxx": "math.FA", "46Exx": "math.FA",
    "46Fxx": "math.FA", "46Gxx": "math.FA",
    "46Hxx": "math.FA", "46Lxx": "math.OA", "46Mxx": "math.FA",
    "47Axx": "math.FA", "47Bxx": "math.FA", "47Dxx": "math.FA", "47Hxx": "math.FA",
    "49Jxx": "math.OC", "49Kxx": "math.OC",
    "51Axx": "math.MG", "51Mxx": "math.MG", "51Nxx": "math.MG",
    "52Axx": "math.MG", "52Bxx": "math.MG", "52Cxx": "math.MG",
    "53Bxx": "math.DG", "53Cxx": "math.DG",
    "54Axx": "math.GN", "54Bxx": "math.GN", "54Cxx": "math.GN", "54Dxx": "math.GN",
    "54Exx": "math.GN", "54Fxx": "math.GN", "54Gxx": "math.GN", "54Hxx": "math.GN",
    "55Mxx": "math.AT", "55Nxx": "math.AT", "55Pxx": "math.AT", "55Qxx": "math.AT", "55Rxx": "math.AT", "55Uxx": "math.AT",
    "57Kxx": "math.GT", "57Mxx": "math.GT", "57Nxx": "math.GT", "57Qxx": "math.GT",
    "58Axx": "math.DG", "58Cxx": "math.DG", "58Dxx": "math.DG",
    "60Axx": "math.PR", "60Bxx": "math.PR", "60Exx": "math.PR",
    "60Fxx": "math.PR", "60Gxx": "math.PR", "60Hxx": "math.PR",
    "60Jxx": "math.PR",
    "62Cxx": "math.ST", "62Exx": "math.ST", "62Fxx": "math.ST",
    "65Dxx": "math.NA", "65Fxx": "math.NA", "65Lxx": "math.NA",
    "68Qxx": "cs.CC", "68Rxx": "cs.DM",
    "90Cxx": "math.OC",
    "81Pxx": "quant-ph",
    "94Axx": "math.IT",
    "94Bxx": "math.IT",
}
# Every area of ModernMath is a core area of Tau Ceti (algebra, analysis, topology, logic,
# ...), so every roadmap says core = true.

# The name of a sub-area's roadmap where its MSC2020 title would give it the name of an
# entry's roadmap. Tau Ceti's ids are unique over all its roadmaps (roadmap_ids.py), so
# the entry keeps its name, and the sub-area takes one that says what MSC2020 puts under
# it and that TauCetiRoadmap does not use. TopologicalFieldTheory would read as a
# topological quantum field theory. The title of 20Axx and the first part of the title of
# 81Pxx are both Foundations.
NAME = {"12Jxx": "TopologicalFieldsAndValuations", "13Exx": "ChainConditionsInCommutativeRings",
        "16Txx": "HopfAlgebrasAndQuantumGroups",
        "20Axx": "FoundationsOfGroupTheory",
        "30Fxx": "RiemannSurfaceTheory",
        "46Fxx": "DistributionsAndGeneralizedFunctions",
        "60Jxx": "MarkovChainsAndMarkovProcesses"}

SUPPLIERS = {"mathlib": "Mathlib", "tauceti": "Tau Ceti"}
SUPPLIED = ("same", "general", "definition")
# The axioms a declaration of Mathlib or Tau Ceti may rest on (#print axioms); any other,
# sorryAx included, means it is no proof in Lean's standard foundations. A declaration whose
# inventory records no axioms is not accepted either (supplier_problems).
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
TARGETS = ("definition", "theorem", "proposition", "lemma", "corollary")
KIND_NAME = {"definition": "Definition", "theorem": "Theorem", "proposition": "Proposition",
             "lemma": "Lemma", "corollary": "Corollary", "example": "Example",
             "remark": "Remark", "conjecture": "Conjecture", "table": "Table"}

NOTE = ("**`README.md` is the definitive roadmap document**: its conventions, layers, worked\n"
        "examples, provenance and references are the specification. This file states target\n"
        "signatures as `sorry`-forms; it is **not** an exhaustive checklist, and discharging every\n"
        "statement here neither finishes a layer nor the roadmap.")


ABBREVIATION = {"er": "equivalence relation", "ers": "equivalence relations"}
LOCATOR = re.compile(r"^(Lemma|Theorem|Proposition|Corollary|Definition|Section|Remark|Example"
                     r"|Exercise|Chapter|Conjecture|Problem|Question)s?\b")
CITE = re.compile(r"\{cite(:[a-z]+)?\}`[^`]*`")


def split_title(title):
    """A title's comma-separated parts, without splitting inside $...$."""
    parts, cur, math = [], "", False
    for i, ch in enumerate(title):
        if ch == "$":
            math = not math
        if ch == "," and not math and title[i + 1:i + 2] == " ":
            parts.append(cur.strip())
            cur = ""
            continue
        cur += ch
    return [x for x in parts + [cur.strip()] if x]


def is_names(part):
    """Whether a part of a title only names people: Effros, Becker–Kechris, Wadge."""
    words = re.findall(r"[^\W\d_]+", re.sub(r"\$[^$]*\$", "", part))
    return bool(words) and all(w[:1].isupper() or w in ("and", "de", "van", "von") for w in words)


def default_name(title):
    """The name of the roadmap of a sub-area: its MSC2020 title up to the first comma,
    semicolon or parenthesis, in CamelCase (SetTheory; SelfadjointOperatorAlgebras)."""
    return camel(re.split(r"[,;(]", title)[0])


def subarea_name(code, title):
    """The name of the roadmap of the sub-area code, whose MSC2020 title is title: its
    name in NAME, or else default_name(title)."""
    return NAME.get(code) or default_name(title)


def heading(it, prefix=None):
    """The heading of a section: the part of the statement's title that describes it.
    A title that only attributes the statement (Becker–Kechris; Lemma 5.1 of a paper)
    gives way to the words of its label, followed by the names it gives, as in
    "Topological realisation (Becker–Kechris)"; prefix is a first word that the labels of
    the entry share (cc-), which is dropped."""
    slug = [w for w in (it["label"] or "").split(":", 1)[-1].split("-") if w]
    if prefix and len(slug) > 1 and slug[0] == prefix:
        slug = slug[1:]
    slug = [ABBREVIATION.get(w, w) for w in slug]
    parts = split_title(it["title"] or "")
    plain = [x for x in parts if not CITE.search(x) and not LOCATOR.match(x) and not is_names(x)]
    if plain:
        return ", ".join(plain)
    names = [CITE.sub("", x).strip() for x in parts if is_names(CITE.sub("", x).strip())
             and not LOCATOR.match(x)]
    names = [x for x in dict.fromkeys(names) if x]
    known = {w.lower(): w for x in names for w in re.findall(r"[^\W\d_]+", x)}
    if not slug:
        return ", ".join(names) or KIND_NAME[it["kind"]]
    if names and all(w.lower() in known or len(w) <= 3 for w in slug):
        return ", ".join(names)       # the label only names the people: thm-hkl, thm-effros
    words = " ".join(known.get(w.lower(), w) for w in slug)
    words = words[:1].upper() + words[1:]
    if set(known) <= {w.lower() for w in slug}:
        return words                  # the names are in the words already: Effros dichotomy
    return f"{words} ({', '.join(names)})" if names else words


def camel(slug):
    return "".join(w[:1].upper() + w[1:] for w in re.split(r"[^A-Za-z0-9]+", slug) if w)


# --------------------------------------------------------------------------- reading

def read_myst(stem):
    """The MyST twin of an entry: its title, its opening, and its items in order: the
    subsections ("section", label, title) and the blocks ("block", kind, label, title,
    body), where the prose between statements is a block of kind "text", which starts at
    a deeper heading (### Title, and its label) if there is one. Proofs and figures are
    left out; the History and the formalisation note that end an entry are cut off."""
    text = (ROOT / layout.myst_rel(stem)).read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)  # the front matter
    lines = text.split("\n")
    title, opening, items, pending = "", None, [], None
    buf, buf_label = [], None

    def flush():
        nonlocal buf, buf_label, opening
        body = "\n".join(buf).strip("\n")
        if opening is None:
            opening = body
        elif body.strip():
            items.append(dict(type="block", kind="text", label=buf_label, title="", body=body))
        buf, buf_label = [], None

    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith(("% history", "% formalisation-note")):
            break
        if line.startswith("%"):
            i += 1
            continue
        m = re.match(r"^\((sec-[^)]*)\)=\s*$", line)
        if m:
            pending = m.group(1)
            i += 1
            continue
        h = re.match(r"^(#+) (.*)$", line)
        if h and len(h.group(1)) == 1 and not title:
            title, pending = h.group(2).strip(), None
            i += 1
            continue
        if h and len(h.group(1)) == 2:
            flush()
            items.append(dict(type="section", label=pending, title=h.group(2).strip()))
            pending = None
            i += 1
            continue
        if h:
            flush()
            buf_label, pending = pending, None
            buf = [f"**{h.group(2).strip()}.**", ""]
            i += 1
            continue
        b = re.match(r"^(:{3,}|`{3,})\{([a-z:]+)\}\s*(.*)$", line)
        if b:
            fence, kind, head = b.group(1), b.group(2), b.group(3).strip()
            j, label, body = i + 1, None, []
            while j < len(lines) and re.match(r"^:[a-z-]+:", lines[j]):
                lm = re.match(r"^:(?:label|name):\s*(\S+)", lines[j])
                if lm:
                    label = lm.group(1)
                j += 1
            while j < len(lines) and lines[j].rstrip() != fence:
                body.append(lines[j])
                j += 1
            if kind == "table" or kind.startswith("prf:") and kind != "prf:proof":
                flush()
                items.append(dict(type="block", kind=kind.split(":")[-1], label=label, title=head,
                                  body="\n".join(body).strip("\n")))
            i = j + 1
            continue
        buf.append(line)
        i += 1
    flush()
    return title, opening or "", items


def latex_label(myst_label):
    """sec-vaught-transforms -> sec:vaught-transforms, as layout.myst_id reverses."""
    return myst_label.replace("-", ":", 1) if myst_label else None


def conventions(part):
    """The paragraph of conventions of an area's introduction (MyST), as Markdown."""
    text = (ROOT / "myst" / part / "index.md").read_text(encoding="utf-8")
    m = re.search(r"^\*\*Conventions\.\*\*", text, re.M)
    if not m:
        return ""
    out = []
    for para in re.split(r"\n\s*\n", text[m.start():]):
        if re.match(r"^(```|:::|#|\(|%)", para.strip()):
            break
        out.append(para.strip())
    return "\n\n".join(out)[len("**Conventions.**"):].strip()


def tags():
    out = {}
    for line in (ROOT / "latex" / "tags").read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            tag, label = line.split(None, 1)
            out.setdefault(label.strip(), tag)
    return out


def strand_of_stems():
    """sub-area code -> (title, [stems]), the entries of each strand in document order."""
    starts = dict(layout.strands())
    out, cur = {}, None
    for stem in layout.stems():
        if layout.is_intro(stem):
            continue
        if stem in starts:
            code, title = starts[stem].split(None, 1)
            cur = out.setdefault(code, (title, []))
        if cur is not None:
            cur[1].append(stem)
    return out


class Library:
    """Everything read once: the LaTeX structure, the MyST text, links, codes, tags."""

    def __init__(self):
        self.src = site_map.read(layout.LATEX)
        self.alias = self.src["aliases"]
        self.statements = {s["label"]: s for s in self.src["statements"]}
        # Translate data-schema failures at the reader boundary, without hiding errors
        # in planning, rendering or validation behind an input-error exit status.
        try:
            self.sources = formal.sources()
            if not isinstance(self.sources, dict) or not all(
                    isinstance(k, str) and isinstance(v, dict) for k, v in self.sources.items()):
                raise ValueError("sources.yaml must map source names to source metadata")
            self.source_data_problems = inventory_problems(self.sources)
            self.links = formal.links()
            for label, links in self.links.items():
                if not isinstance(label, str) or not all(
                        isinstance(l["source"], str) and isinstance(l["match"], str)
                        and all(isinstance(d, str) for d in l["decls"]) for l in links):
                    raise ValueError(f"invalid formal link for {label!r}")
            self.data = formal.data()
        except (KeyError, TypeError, AttributeError, formal.yaml.YAMLError) as exc:
            raise ValueError(f"invalid formal sources, links or declaration inventory: {exc}") from exc
        self.strands = strand_of_stems()
        self.subarea = {s: code for code, (_, stems) in self.strands.items() for s in stems}
        classes = msc.read()
        self.codes = {e["stem"]: e for e in msc.read_entries(classes)}
        self.msc_title = {c: msc.title(c, r) for c, r in classes.items()}
        self.bib = make_vaults.read_bib()
        self.tags = tags()
        self.entry_label = {e["file"]: e["label"] for e in self.src["entries"]}
        self.entry_title = {e["file"]: e["title"] for e in self.src["entries"]}
        self.section_entry = {e["label"]: e["file"] for e in self.src["entries"]}
        self.subsection = {s["label"]: s for s in self.src["subsections"] if s["label"]}
        slugs = {}
        for stem in self.subarea:
            slugs.setdefault(layout.unnumbered(stem.split("/")[1]), []).append(stem)
        self.name = {}
        for slug, stems in slugs.items():
            for stem in stems:
                self.name[stem] = camel(slug) + (camel(layout.unnumbered(stem.split("/")[0]))
                                                 if len(stems) > 1 else "")
        # The labels that some statement needs: an example among them is a section of its
        # roadmap, not a worked example, so that the needs can cite it.
        self.used = {u for s in self.src["statements"] for u in self.needs(s["label"])}
        self.tables = {}      # tab:x -> the entry whose MyST version has the table
        for stem in self.subarea:
            for t in re.findall(r"^:name:\s*(tab-\S+)", (ROOT / layout.myst_rel(stem))
                                .read_text(encoding="utf-8"), re.M):
                self.tables[latex_label(t)] = stem
        self._plans = {}

    def canon(self, label):
        seen = set()
        while label in self.alias:
            if label in seen:
                raise ValueError(f"a cycle of label aliases includes {label}")
            seen.add(label)
            label = self.alias[label]
        return label

    def supplied(self, label):
        """Covering links with consistent pinned inventory evidence, not just a mention.

        This verifies recorded contracts, not the mathematical match or a new Lean build.
        A partial/related link, or an invalid covering link, never removes a target. Only a
        definition or a result is supplied: an example keeps its place, a section when a
        statement uses it, whatever its links say (the link of ex:first-order-structures
        leaves out two of its examples), and so does a remark. Plan, the closures and the
        Writer all read this, so that a section is never also cited as a declaration.
        """
        label = self.canon(label)
        if self.statements.get(label, {}).get("kind") not in TARGETS:
            return []
        return [l for l in self.links.get(label, [])
                if l["source"] in SUPPLIERS and l["match"] in SUPPLIED
                and not supplier_problems(self, l)]

    def raw_needs(self, label):
        """Statement and proof dependencies, including self-edges, before rendering."""
        label = self.canon(label)
        d = self.src["deps"].get(label, {"statement": [], "proof": []})
        return list(dict.fromkeys(self.canon(x) for x in d["statement"] + d["proof"]))

    def needs(self, label):
        return [x for x in self.raw_needs(label) if x != self.canon(label)]

    def owner(self, label):
        label = self.canon(label)
        return (self.statements.get(label, {}).get("file") or self.section_entry.get(label)
                or self.subsection.get(label, {}).get("file") or self.tables.get(label))

    def role(self, label):
        """What a label is in the roadmaps: "target" (a numbered section), "supplied" (a
        statement with a verified covering declaration contract), "prose" (a remark, a
        conjecture, a table: text, which is no section), "entry" (an entry's own label: its
        roadmap as a whole), "layer" (a subsection), or None when no entry of a sub-area
        defines it. Plan gives its items the same roles, from the MyST kinds; this reads the
        LaTeX kinds, so that it can be asked before the plan of the label's entry exists."""
        label = self.canon(label)
        st = self.statements.get(label)
        if st is not None:
            if st["file"] not in self.subarea:
                return None
            if st["kind"] in TARGETS:
                return "supplied" if self.supplied(label) else "target"
            if st["kind"] == "example" and label in self.used:
                return "target"
            return "prose"
        if label in self.section_entry:
            return "entry" if self.section_entry[label] in self.subarea else None
        if label in self.subsection:
            return "layer" if self.subsection[label]["file"] in self.subarea else None
        return "prose" if label in self.tables else None

    def terminals(self, label):
        """The needs of a statement with prose seen through. A remark (or a conjecture, or
        a table) that a statement uses is no section of a roadmap: what it rests on is
        what its own \\uses list, so the statement needs that, transitively. In the order
        of the needs, depth first; the label itself is among them when prose leads back to
        it, so that such a cycle stays visible in the Needs paragraph and its check."""
        label = self.canon(label)
        cache = self.__dict__.setdefault("_terminals", {})
        if label not in cache:
            out, seen, stack = [], set(), [iter(self.needs(label))]
            while stack:
                u = next(stack[-1], None)
                if u is None:
                    stack.pop()
                    continue
                if u in seen:
                    continue
                seen.add(u)
                if u != label and self.role(u) == "prose":
                    stack.append(iter(self.needs(u)))
                else:
                    out.append(u)
            cache[label] = out
        return cache[label]

    def plan(self, stem):
        if stem not in self._plans:
            self._plans[stem] = Plan(self, stem)
        return self._plans[stem]

    def nothing_to_formalise(self, stem):
        """Whether an entry would be a roadmap without a section: Mathlib or Tau Ceti supplies
        all its definitions and results, or it has none. Nothing can be needed from it: a
        need of the entry, or of a part of it, is a need of those declarations and of what
        its prose rests on (held, Library.terminals). A target that only the LaTeX version
        has is still to be formalised, so that the entry is kept and the checks report it."""
        cache = self.__dict__.setdefault("_nothing", {})
        if stem not in cache:
            cache[stem] = not self.plan(stem).built and not any(
                st["file"] == stem and self.role(label) == "target"
                for label, st in self.statements.items())
        return cache[stem]


# --------------------------------------------------------------------------- planning

class Plan:
    """The layers and sections of one entry's roadmap, and where each label goes.

    myst is (title, opening, items) as read_myst gives it; it is read from the entry when
    omitted (tests pass it)."""

    def __init__(self, lib, stem, myst=None):
        self.lib, self.stem, self.name = lib, stem, lib.name[stem]
        self.title, self.opening, items = myst if myst is not None else read_myst(stem)
        self.notes = []
        self.advisories = []  # the same facts as the notes, for the JSON report
        mine = {s["label"] for s in lib.src["statements"] if s["file"] == stem}
        used = lib.used
        # Group the items into layers: one per subsection; what comes before the first
        # subsection is a layer of its own, titled by the entry.
        groups, cur = [], None
        for it in items:
            if it["type"] == "section":
                cur = dict(label=latex_label(it["label"]), title=it["title"], items=[])
                groups.append(cur)
                continue
            if cur is None:
                cur = dict(label=lib.entry_label.get(stem), title=self.title, items=[])
                groups.append(cur)
            it = dict(it, label=lib.canon(latex_label(it["label"])) if it["label"] else None)
            cur["items"].append(it)
        self.examples = []
        for g in groups:
            for it in g["items"]:
                lab = it["label"]
                if it["kind"] in TARGETS and lab and lib.supplied(lab):
                    it["role"] = "supplied"
                elif it["kind"] in TARGETS or (it["kind"] == "example" and lab in used):
                    it["role"] = "target"
                elif it["kind"] == "example":
                    it["role"] = "example"
                    self.examples.append(it)
                else:
                    it["role"] = "prose"
                if lab and lab not in lib.statements and it["kind"] not in ("remark", "table", "text"):
                    self.notes.append(f"{stem}: {lab} is in the MyST version but not in the LaTeX one")
        groups = [g for g in groups if any(it["role"] in ("target", "supplied", "prose")
                                           for it in g["items"])]
        for g in groups:
            for it in g["items"]:
                it["group"] = g["label"]   # the subsection the item is written in
        self.layers = self.merge(self.order(groups))
        firsts = [lab.split(":", 1)[-1].split("-")[0] for lab in mine]
        top = max(set(firsts), key=firsts.count) if firsts else None
        self.prefix = top if top and len(top) <= 4 and firsts.count(top) * 2 >= len(firsts) else None
        self.where = {}      # label -> "§k.i" (targets), "Layer k" (others)
        self.heads = {}      # "§k.i" -> the heading of the section (MyST)
        self.layer_refs = {}  # subsection label -> the layers that hold its sections
        for k, g in enumerate(self.layers, 1):
            g["n"] = k
            if g["label"]:
                self.where.setdefault(g["label"], f"Layer {k}")
            i = 0
            for it in g["items"]:
                lab = it["label"]
                if it.get("group"):
                    self.where.setdefault(it["group"], f"Layer {k}")
                if it["role"] == "target":
                    i += 1
                    it["id"] = f"{k}.{i}"
                    self.heads[f"§{k}.{i}"] = heading(it, self.prefix)
                    if lab:
                        self.where[lab] = f"§{k}.{i}"
                    if it.get("group") and f"Layer {k}" not in self.layer_refs.setdefault(it["group"], []):
                        self.layer_refs[it["group"]].append(f"Layer {k}")
                elif lab and it["role"] != "example":
                    self.where.setdefault(lab, f"Layer {k}")
        self.built = {f"Layer {g['n']}" for g in self.layers
                      if any(it["role"] == "target" for it in g["items"])}
        for n, it in enumerate(self.examples, 1):
            it["n"] = n
            self.where[it["label"]] = f"worked example {n}"

    def advise(self, kind, text, **detail):
        self.notes.append(f"{self.stem}: {text}")
        self.advisories.append(dict(entry=self.stem, kind=kind, text=text, **detail))

    def order(self, groups):
        """The layers in build order, so that no section needs one of a later layer (a gap,
        in Tau Ceti's words). The subsections are ordered by what their sections need, seen
        through prose (Library.terminals), keeping the order of the entry where it is one:
        among the subsections whose needs are met, the first in the entry comes next, and
        one whose cited remarks are already placed is preferred (the reading order, which
        never overrides a need).

        Subsections that need each other (a cycle of subsections, while no section needs
        itself) are divided: their sections are taken in passes, each pass taking, from the
        first of those subsections with sections whose needs are met, every such section; a
        pass becomes a layer, titled by its subsection and numbered as its part. A remark or
        a supplied statement goes with the next section of its subsection, so that the text
        keeps its order. No section, statement or need is dropped or changed.

        A subsection of the entry that a section cites is what it holds: its sections and
        what its prose needs. The subsection holding the section, or the roadmap itself, is
        no need of a layer (the section would need itself: coverage_problems reports it). A
        subsection of another roadmap leads back into this one only through its prose; a
        need found that way and left unmet is a gap, which check reports."""
        lib = self.lib
        targets = {}   # label -> the index of its subsection, for the sections of the entry
        for n, g in enumerate(groups):
            for it in g["items"]:
                if it["role"] == "target" and it["label"]:
                    targets[it["label"]] = n
        by_label = {g["label"]: n for n, g in enumerate(groups) if g["label"]}
        entry = lib.entry_label.get(self.stem)

        def needs(label):
            out, opened = [], set()

            def reach(u):
                if u in targets:
                    out.append(u)
                elif u in by_label and u != entry and u not in opened:
                    opened.add(u)
                    if by_label[u] == targets[label]:
                        return                       # the subsection holding the section
                    for it in groups[by_label[u]]["items"]:
                        if it["role"] == "target" and it["label"]:
                            out.append(it["label"])
                        elif it["role"] == "prose" and it["label"]:
                            for v in lib.terminals(it["label"]):
                                reach(v)
            for u in lib.terminals(label):
                reach(u)
            return [u for u in dict.fromkeys(out) if u != label]
        deps = {t: needs(t) for t in targets}
        after = {n: set() for n in range(len(groups))}
        for t, n in targets.items():
            after[n].update(targets[u] for u in deps[t] if targets[u] != n)
        # The reading order, as a preference: a section or a supplied statement that cites a
        # remark (or anything else of the entry) comes after the subsection holding it, as
        # long as no section needs a later one for that.
        own = {it["label"]: n for n, g in enumerate(groups) for it in g["items"] if it["label"]}
        soft = {n: set(after[n]) for n in range(len(groups))}
        for n, g in enumerate(groups):
            for it in g["items"]:
                if it["label"] and it["role"] in ("target", "supplied"):
                    soft[n].update(own[u] for u in lib.needs(it["label"]) if own.get(u, n) != n)
        comps = strongly_connected(range(len(groups)), after)
        comp_of = {v: i for i, c in enumerate(comps) for v in c}
        cafter = {i: {comp_of[m] for v in c for m in after[v]} - {i} for i, c in enumerate(comps)}
        csoft = {i: {comp_of[m] for v in c for m in soft[v]} - {i} for i, c in enumerate(comps)}
        done, seq = set(), []
        while len(seq) < len(comps):
            ready = [i for i in range(len(comps)) if i not in done and cafter[i] <= done]
            i = min([i for i in ready if csoft[i] <= done] or ready, key=lambda i: comps[i][0])
            done.add(i)
            seq.append(i)
        layers = []
        for i in seq:
            if len(comps[i]) == 1:
                layers.append(dict(groups[comps[i][0]], group=groups[comps[i][0]]["label"]))
            else:
                layers += self.divide(groups, comps[i], deps)
        firsts = [comps[i][0] for i in seq]
        if firsts != sorted(firsts):
            self.advise("reordered", "the layers are not in the order of the subsections (a "
                        "subsection needs a later one): " + ", ".join(g["title"] for g in layers),
                        layers=[g["title"] for g in layers])
        return layers

    def divide(self, groups, members, deps):
        """The layers into which subsections that need each other are divided (see order)."""
        todo = {n: [it["label"] for it in groups[n]["items"] if it["role"] == "target" and it["label"]]
                for n in members}
        inside = {t for n in members for t in todo[n]}
        done, passes, cyclic = set(), [], False
        while any(todo[n] for n in members):
            for n in members:
                take, grew = [], True
                while grew:
                    grew = False
                    for t in todo[n]:
                        if t not in take and all(u in done or u in take or u not in inside
                                                 for u in deps[t]):
                            take.append(t)
                            grew = True
                if take:
                    break
            else:   # a cycle of sections: nothing can be divided further
                n = next(n for n in members if todo[n])
                take, cyclic = list(todo[n]), True
            done.update(take)
            todo[n] = [t for t in todo[n] if t not in take]
            passes.append((n, take))
        count = {n: sum(1 for m, _ in passes if m == n) for n in members}
        seen = {n: 0 for n in members}
        out = []
        for n, take in passes:
            seen[n] += 1
            g = groups[n]
            out.append(dict(label=g["label"] if seen[n] == 1 else None, group=g["label"],
                            title=g["title"] if count[n] == 1 else
                            f"{g['title']} (part {seen[n]} of {count[n]})",
                            items=[], part=n, take=set(take)))
        # Each item goes with the pass of its own section, or of the next section of its
        # subsection (the last one for what follows the last section).
        for n in members:
            mine = [layer for layer in out if layer["part"] == n]
            items = groups[n]["items"]
            home = [None] * len(items)
            for j, it in enumerate(items):
                if it["role"] == "target" and it["label"]:
                    home[j] = next(layer for layer in mine if it["label"] in layer["take"])
            nxt = None
            for j in range(len(items) - 1, -1, -1):
                nxt = home[j] = home[j] or nxt
            prev = None
            for j, it in enumerate(items):
                prev = home[j] = home[j] or prev
                (home[j] or mine[-1])["items"].append(it)
        for layer in out:
            del layer["take"], layer["part"]
        titles = [groups[n]["title"] for n in members]
        if cyclic:
            self.advise("unsplittable", f"the subsections {', '.join(titles)} need each other and "
                        "their sections form a cycle, so no division of them is in build order; a "
                        "layer cites a later one", subsections=titles,
                        layers=[layer["title"] for layer in out])
        else:
            self.advise("divided", f"the subsections {', '.join(titles)} need each other; they are "
                        "divided into the layers " + ", ".join(layer["title"] for layer in out)
                        + ", in build order", subsections=titles,
                        layers=[layer["title"] for layer in out])
        return out

    def merge(self, layers):
        """A subsection without sections (notation, background, remarks or supplied statements
        only) is no layer of a roadmap: Tau Ceti reads a layer without sections as a work item
        that is still to be divided into sections. Its text opens the next layer with sections,
        under its title in bold, or closes the last one."""
        def built(g):
            return any(it["role"] == "target" for it in g["items"])
        if all(built(g) for g in layers) or not any(built(g) for g in layers):
            if layers and not any(built(g) for g in layers):
                self.advise("unbuilt", "no subsection has a section, so every layer is text only",
                            layers=[g["title"] for g in layers])
            return layers
        out, pending = [], []

        def text(g):
            title = g["title"].rstrip()
            head = [] if g["label"] and g["label"] == self.lib.entry_label.get(self.stem) else [
                dict(type="block", kind="text", label=None, title="", role="prose", group=g["label"],
                     body=f"**{title}**" if title.endswith((".", "?", "!")) else f"**{title}.**")]
            return head + g["items"]
        for g in layers:
            if built(g):
                if pending:
                    self.advise("merged", "the subsections " + ", ".join(p["title"] for p in pending)
                                + f" have no sections; their text opens the layer {g['title']}",
                                subsections=[p["title"] for p in pending], into=g["title"])
                g = dict(g, items=[it for p in pending for it in text(p)] + g["items"])
                pending = []
                out.append(g)
            else:
                pending.append(g)
        if pending:
            self.advise("merged", "the subsections " + ", ".join(p["title"] for p in pending)
                        + f" have no sections; their text closes the layer {out[-1]['title']}",
                        subsections=[p["title"] for p in pending], into=out[-1]["title"])
            out[-1] = dict(out[-1], items=out[-1]["items"] + [it for p in pending for it in text(p)])
        return out


def strongly_connected(nodes, edges):
    """The strongly connected components of a graph (Tarjan, iteratively), each sorted."""
    index, low, stack, on, out, counter = {}, {}, [], set(), [], [0]
    for root in nodes:
        if root in index:
            continue
        work = [(root, iter(sorted(edges[root])))]
        index[root] = low[root] = counter[0]
        counter[0] += 1
        stack.append(root)
        on.add(root)
        while work:
            v, it = work[-1]
            w = next(it, None)
            if w is not None:
                if w not in index:
                    index[w] = low[w] = counter[0]
                    counter[0] += 1
                    stack.append(w)
                    on.add(w)
                    work.append((w, iter(sorted(edges[w]))))
                elif w in on:
                    low[v] = min(low[v], index[w])
                continue
            work.pop()
            if work:
                low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                comp = []
                while True:
                    w = stack.pop()
                    on.discard(w)
                    comp.append(w)
                    if w == v:
                        break
                out.append(sorted(comp))
    return out


# --------------------------------------------------------------------------- writing

class Writer:
    """Turns the text of one entry into the Markdown of its roadmap."""

    def __init__(self, lib, plan, exported):
        self.lib, self.plan, self.exported = lib, plan, exported
        self.cited = []         # bibliography keys, in order of first citation
        self.supplier = {}      # label -> its links to Mathlib or Tau Ceti, for the contracts
        self.other = {}         # roadmap name -> set of section ids needed from it
        self.missing = set()    # entries needed but not exported
        self.eq = {}            # equation label -> where it is displayed
        for g in plan.layers:
            for it in g["items"]:
                for e in re.findall(r"\$\$\s*\((eq-[^)]+)\)", it.get("body", "")):
                    self.eq[e] = f"§{it['id']}" if it.get("id") else f"Layer {g['n']}"

    def locate(self, label):
        """Where a label of ModernMath is, seen from this roadmap: ("lib", links),
        ("own", "§2.3" or "Layer 2" or "worked example 1"), ("other", stem, where or
        None), or None for a label outside the entries of the sub-areas."""
        lib = self.lib
        label = lib.canon(label)
        links = lib.supplied(label)
        if links:
            return ("lib", links)
        if label in self.plan.where:
            return ("own", self.plan.where[label])
        stem = (lib.statements.get(label, {}).get("file") or lib.section_entry.get(label)
                or (lib.subsection.get(label) or {}).get("file") or lib.tables.get(label))
        if stem is None or stem not in lib.subarea:
            return None
        if stem == self.plan.stem:
            return None           # the entry itself, or a part of it that is no section
        if label == lib.entry_label.get(stem):
            return ("other", stem, None)
        return ("other", stem, lib.plan(stem).where.get(label))

    def mention(self, label):
        """A reference to a label in running text."""
        loc = self.locate(label)
        if loc is None:
            return None
        if loc[0] == "lib":
            l = loc[1][0]
            st = self.lib.statements.get(self.lib.canon(label), {})
            name = f"{SUPPLIERS[l['source']]} `{l['decls'][0]}`"
            return f"{self.text(st['title'])} ({name})" if st.get("title") else name
        if loc[0] == "own":
            return loc[1]
        if self.lib.nothing_to_formalise(loc[1]):
            # No roadmap is written for it, so its name would point nowhere.
            url, label = f"{layout.SITE}/{layout.myst_slug(loc[1])}", self.lib.canon(label)
            if label != self.lib.entry_label.get(loc[1]):
                url += f"#{layout.myst_id(label)}"
            return f"the ModernMath page [{self.text(self.lib.plan(loc[1]).title)}]({url})"
        name = self.lib.name[loc[1]]
        return f"{name} {loc[2]}" if loc[2] else name

    def need(self, label, layer=None, holder=None, _open=frozenset()):
        """What a section of the given layer, written in the subsection holder, needs for a
        label it needs, as a list of ("own", id), ("other", name, id) and ("lib", library,
        decls), recording the label for the bookkeeping (suppliers, roadmaps built on,
        entries missing from the export). Prose (a remark, a table) is no section and is
        seen through before this (Library.terminals).

        A subsection, or another roadmap as a whole, stands for what it holds (held): the
        layers that hold its sections, one by one (Tau Ceti's tooling reads no dependency
        from the bare name of a roadmap, and a layer without sections stands for none of
        them), the declarations of its supplied statements, and what its prose needs, seen
        through as a remark is. The subsection holding the section, and its own roadmap,
        stand for nothing: the section would need itself, which coverage_problems reports.
        expected_needs reads the same from the source graph; keep the two in step."""
        lib = self.lib
        label = lib.canon(label)
        loc = self.locate(label)
        if loc is None:
            return []
        if loc[0] == "lib":
            self.supplier.setdefault(label, loc[1])
            l = loc[1][0]
            return [("lib", SUPPLIERS[l["source"]], l["decls"])]
        own = loc[0] == "own"
        plan = self.plan if own else lib.plan(loc[1])
        role, extra = lib.role(label), []
        if role in ("entry", "layer"):
            if own and (role == "entry" or label == holder) or label in _open:
                return []
            ids, items = held(lib, plan, label)
            inner = {it["label"] for it in items if it["role"] in ("target", "supplied") and it["label"]}
            for it in items:
                if it["label"] and it["role"] == "supplied":
                    extra += self.need(it["label"], layer, holder)
                elif it["label"] and it["role"] == "prose":
                    for u in lib.terminals(it["label"]):
                        if u not in inner:
                            extra += self.need(u, layer, holder, _open | {label})
        else:
            where = loc[1] if own else loc[2]
            ids = [where] if where and where.startswith("§") else []
        if own:
            return [("own", i) for i in ids if i != f"Layer {layer}"] + extra
        if not ids:
            return extra          # nothing of the roadmap itself is needed
        stem = loc[1]
        if stem not in self.exported:
            self.missing.add(stem)
        name = lib.name[stem]
        self.other.setdefault(name, set()).update(ids)
        return [("other", name, i) for i in ids] + extra

    @staticmethod
    def needs_text(found):
        """The references of a *Needs:* paragraph or a Dependencies block, in the order
        Tau Ceti's tooling reads them: this roadmap's own sections first, then the other
        roadmaps, then Mathlib and Tau Ceti, each run closed by a semicolon. Every
        reference to another roadmap names a section or a layer of it."""
        own, others, libs = [], {}, {"Mathlib": [], "Tau Ceti": []}
        for f in found:
            if f is None:
                continue
            if f[0] == "own":
                own.append(f[1])
            elif f[0] == "other":
                if not f[2]:
                    raise ValueError(f"a need of the roadmap {f[1]} as a whole must name its layers")
                others.setdefault(f[1], []).append(f[2])
            else:
                libs[f[1]] += [f"`{d}`" for d in f[2]]
        parts = []
        if own:
            parts.append(", ".join(sorted(dict.fromkeys(own), key=section_key)))
        for name, ids in others.items():
            ids = sorted(dict.fromkeys(ids), key=section_key)
            parts.append(f"{name} " + ", ".join(ids))
        for name, decls in libs.items():
            if decls:
                parts.append(f"{name} " + ", ".join(dict.fromkeys(decls)))
        return "; ".join(parts)

    def text(self, md):
        """MyST to plain Markdown: references, citations and equation references."""
        def statement(m):
            label = latex_label(m.group(1))
            return self.mention(label) or f"`{label}`"

        def section(m):
            text, label = m.group(1), latex_label(m.group(2))
            if label.startswith("sec:about-"):
                return text           # an area of ModernMath
            if self.lib.canon(label) == self.lib.entry_label.get(self.plan.stem):
                return text or "this roadmap"   # the entry itself, not its first layer
            where = self.mention(label) or f"`{label}`"
            return f"{text} ({where})" if text else where

        def cite(m):
            keys = [k.strip() for k in m.group(2).split(",")]
            for k in keys:
                if k not in self.cited:
                    self.cited.append(k)
            return ", ".join(f"[{k}]" for k in keys)

        def eq(m):
            where = self.eq.get(m.group(1))
            return f"the display in {where}" if where else "the display above"

        md = re.sub(r"\{prf:ref\}`([^`<]*?)`", statement, md)
        md = re.sub(r"\{prf:ref\}`[^`<]*<([^>]+)>`", statement, md)
        md = re.sub(r"\[([^\]]*)\]\(#((?:sec|tab)-[^)]+)\)", section, md)
        md = re.sub(r"\[([^\]]*)\]\(#fig-[^)]+\)", r"\1 (a figure of the ModernMath page)", md)
        md = re.sub(r"\{cite(:[a-z]+)?\}`([^`]+)`", cite, md)
        md = re.sub(r"\{eq\}`([^`]+)`", eq, md)
        md = re.sub(r"\{numref\}`[^`]+`", "the figure of the ModernMath page", md)
        md = re.sub(r"\$\$\s*\((eq-[^)]+)\)", "$$", md)
        return md

    def readme(self):
        plan = self.plan
        # The layers are written first, so that the summary and the bookkeeping know
        # everything the roadmap needs and cites.
        layers = [self.layer(g) for g in plan.layers]
        examples = [self.example(it) for it in plan.examples]
        out = [f"# Roadmap: {self.text(plan.title)}", "", self.summary(), ""]
        conv = conventions(plan.stem.split("/")[0])
        out += ["## Conventions", "", self.text(conv) if conv else
                "The conventions of Mathlib and Tau Ceti.", ""]
        for block in layers:
            out += [block, ""]
        if examples:
            out += ["## Worked examples", ""] + examples
        out += [self.scope(), "", self.contracts(), "", self.provenance(), "", self.references()]
        return "\n".join(out).rstrip() + "\n"

    def summary(self):
        lib, plan = self.lib, self.plan
        opening = self.text(plan.opening)
        targets = [it for g in plan.layers for it in g["items"] if it["role"] == "target"]
        used = {u for it in targets if it["label"] for u in lib.terminals(it["label"])}
        heads = [it for it in targets if it["label"] not in used and it["kind"] != "definition"]
        lines = ["**Summary.** " + opening if opening else "**Summary.**"]
        if heads:
            lines += ["", "Its headline results, which no other statement of the roadmap uses: "
                      + "; ".join(f"{self.text(heading(it, self.plan.prefix))} (§{it['id']})" for it in heads) + "."]
        parts = [f"{name} ({self.text(lib.plan(stem).title)})"
                 for name, stem in ((lib.name[s], s) for s in self.needed_entries())]
        libs = sorted({SUPPLIERS[ls[0]["source"]] for ls in self.supplier.values()})
        parts += [f"{s}, for the statements listed under Exact supplier contracts" for s in libs]
        if parts:
            lines += ["", "It builds on " + "; ".join(parts) + "."]
        codes = lib.codes.get(plan.stem)
        if codes:
            sec = ", ".join(f"{c} {lib.msc_title[c]}" for c in codes["secondary"])
            lines += ["", f"MSC2020: {codes['primary']} {lib.msc_title[codes['primary']]} (primary)"
                      + (f"; {sec}." if sec else ".")]
        guide = [f"Layer {g['n']}: {self.text(g['title'])}." for g in plan.layers]
        lines += ["", "The layers. " + " ".join(guide)]
        return "\n".join(lines)

    def needed_entries(self):
        by_name = {self.lib.name[s]: s for s in self.lib.subarea}
        return [by_name[n] for n in sorted(self.other)]

    def layer(self, g):
        out = [f"## Layer {g['n']}: {self.text(g['title'])}", ""]
        found = []
        for it in g["items"]:
            role = it["role"]
            if role == "target":
                needs = [f for u in (self.lib.terminals(it["label"]) if it["label"] else [])
                         for f in self.need(u, g["n"], it.get("group"))]
                line = self.needs_text(needs)
                out += [f"### {it['id']} {self.text(heading(it, self.plan.prefix))}", "", self.statement(it), "",
                        f"*Needs:* {line}." if line else "*Needs:* Mathlib.", ""]
                found += [f for f in needs if f and not (f[0] == "own" and
                                                         f[1].startswith(f"§{g['n']}."))]
            elif role == "supplied":
                self.need(it["label"])
                out += [f"**Supplied:** {self.mention(it['label'])}. " + self.statement(it), ""]
            elif role == "prose" and it["kind"] == "text":
                out += [self.text(it["body"]), ""]
            elif role == "prose" and it["kind"] == "table":
                out += [f"**Table.** {self.text(it['title'])}", "", self.text(it["body"]), ""]
            elif role == "prose":
                out += [f"**{KIND_NAME.get(it['kind'], it['kind'].title())}.** " + self.text(it["body"]), ""]
        found = [("own", f"Layer {f[1][1:].split('.')[0]}") if f[0] == "own" and f[1].startswith("§")
                 else f for f in found]
        line = self.needs_text(found)
        out += ["### Dependencies", "", (line + ".") if line else "Mathlib."]
        return "\n".join(out).rstrip()

    def statement(self, it):
        return f"**{KIND_NAME[it['kind']]}.** " + self.text(it["body"])

    def example(self, it):
        return (f"{it['n']}. **{self.text(heading(it, self.plan.prefix))}.** "
                + self.text(it["body"]).replace("\n", "\n   ") + "\n")

    def scope(self):
        plan = self.plan
        owned = "; ".join(f"Layer {g['n']}, {self.text(g['title'])}" for g in plan.layers)
        n = len(plan.layers)
        text = ["## Scope and ownership", "",
                f"This roadmap owns Layers 1-{n}: {owned}." if n > 1 else
                f"This roadmap owns Layer 1, {self.text(plan.layers[0]['title'])}." if n else
                "This roadmap owns no layer."]
        if self.supplier:
            text += ["", "The statements of the topic that Mathlib or Tau Ceti already proves are not "
                     "targets: they are named where they are needed and listed under Exact supplier "
                     "contracts."]
        if self.other:
            text += ["", "What it needs from the roadmaps "
                     + ", ".join(sorted(self.other)) + " is built there."]
        return "\n".join(text)

    def contracts(self):
        lib = self.lib
        out = ["## Exact supplier contracts", ""]
        for source in ("mathlib", "tauceti"):
            rows = []
            for label, links in self.supplier.items():
                st = lib.statements.get(label, {})
                what = self.text(st.get("title") or heading(dict(title="", label=label, kind=st.get("kind"))))
                for l in links:
                    if l["source"] != source:
                        continue
                    decls = []
                    for d in l["decls"]:
                        info = lib.data.get(source, {}).get("declarations", {}).get(d, {})
                        decls.append(f"`{d}`" + (f" (`{info['file']}`)" if info.get("file") else ""))
                    note = f" {self.text(l['note'])}" if l["note"] else ""
                    rows.append(f"- **{what}** ({KIND_NAME.get(st.get('kind'), 'Statement')}, match "
                                f"`{l['match']}`): " + ", ".join(decls) + "." + note)
            if rows:
                pin = lib.sources[source]["commit"]
                out += [f"### From {SUPPLIERS[source]}", "",
                        f"Verified against the declaration inventory pinned to `{pin}`. "
                        "The recorded match is a reviewed contract, not a new Lean build.", ""] + rows + [""]
        for name in sorted(self.other):
            stem = next(s for s in lib.subarea if lib.name[s] == name)
            other = lib.plan(stem)
            ids = sorted(self.other[name], key=section_key)
            titles = {f"Layer {g['n']}": f"(the layer {self.text(g['title'])})" for g in other.layers}
            rows = [f"- {i} " + (self.text(other.heads[i]) if i in other.heads else titles.get(i, ""))
                    for i in ids]
            rows = [r.rstrip() for r in rows]
            status = ("Required roadmap targets included in this export." if stem in self.exported else
                      "**Unresolved in this export.** These targets need their roadmap or "
                      "verified covering declaration contracts.")
            out += [f"### From {name}", "", status, ""] + (rows or [f"- the roadmap as a whole"]) + [""]
        if len(out) == 2:
            out += ["None beyond Mathlib.", ""]
        return "\n".join(out).rstrip()

    def provenance(self):
        lib, plan = self.lib, self.plan
        url = f"{layout.SITE}/{layout.myst_slug(plan.stem)}"
        out = ["## Provenance", "",
               f"This roadmap is written from the ModernMath page [{self.text(plan.title)}]({url}) "
               f"(`latex/entries/{plan.stem}.tex` in <{layout.REPO}>), which proves its statements; "
               f"its text is under {layout.LICENCE} and its Lean code under the Apache License 2.0. "
               "The proofs there are a guide, not part of the specification.", "",
               "| Section | ModernMath |", "| --- | --- |"]
        for g in plan.layers:
            for it in g["items"]:
                if it["role"] == "target" and it["label"]:
                    st = lib.statements.get(it["label"], {})
                    tag = lib.tags.get(it["label"], "")
                    anchor = f"{url}#{layout.myst_id(it['label'])}"
                    works = site_map.literature(st.get("text", ""))
                    self.cited += [k for k in dict.fromkeys(k for k, _ in works) if k not in self.cited]
                    out.append(f"| §{it['id']} | [{KIND_NAME[it['kind']]} {st.get('num', '')}]({anchor})"
                               + (f", tag {tag}" if tag else "")
                               + ("; from " + "; ".join(f"{loc} of [{k}]" if loc else f"[{k}]" for k, loc in works)
                                  if works else "") + " |")
        return "\n".join(out)

    def references(self):
        out = ["## References", ""]
        for key in self.cited:
            out.append(f"- [{key}] " + reference(self.lib.bib.get(key), key))
        if len(out) == 2:
            out.append("None.")
        return "\n".join(out)


def section_key(s):
    return [int(x) for x in re.findall(r"\d+", s)] or [0]


def held(lib, plan, label):
    """What a subsection, or (its entry's label) a roadmap as a whole, holds in the plan of
    its entry: the layers that hold its sections (the parts of a divided subsection, the
    layers with sections of a roadmap), and its items. The text of a subsection without
    sections is held by it, not by the layer it was merged into."""
    if label == lib.entry_label.get(plan.stem):
        return sorted(plan.built, key=section_key), [it for g in plan.layers for it in g["items"]]
    return (list(getattr(plan, "layer_refs", {}).get(label, [])),
            [it for g in plan.layers for it in g["items"] if it.get("group") == label])


def supplied_by(lib, stem):
    """The labels of the statements of an entry that Mathlib or Tau Ceti supplies."""
    return [it["label"] for g in lib.plan(stem).layers for it in g["items"] if it["role"] == "supplied"]


def reference(b, key):
    if not b:
        return f"`{key}` (not in the bibliography of ModernMath)."
    u = lambda s: site_map.untex(s or "").replace("{", "").replace("}", "")  # noqa: E731
    names = make_vaults.split_names(b.get("author") or b.get("editor") or "")
    authors = ", ".join(u(" ".join(reversed([p.strip() for p in n.split(",", 1)])) if "," in n else n)
                        for n in names)
    parts = [authors, f"*{u(b.get('title'))}*"]
    venue = b.get("journal") or b.get("booktitle") or b.get("publisher") or b.get("howpublished")
    if venue:
        parts.append(u(venue) + (f" {u(b['volume'])}" if b.get("volume") else ""))
    if b.get("year"):
        parts.append(f"({b['year']})")
    if b.get("pages"):
        parts.append(u(b["pages"]).replace("--", "-"))
    tail = f" DOI {b['doi']}." if b.get("doi") else (f" <{b['url']}>." if b.get("url") else "")
    return ", ".join(p for p in parts[:3] if p) + "".join(" " + p for p in parts[3:]) + "." + tail


# --------------------------------------------------------------------------- Lean

def statement_file(stem):
    for path in sorted((LEAN / "ModernMath" / "Statements").rglob("*.lean")):
        if f"`{stem}`" in path.read_text(encoding="utf-8"):
            return path
    return None


def suggested(lib, plan, root):
    """Suggested.lean: the statement file of the entry, with the ModernMath modules it
    imports written in place, in the namespace TauCetiRoadmap.<Roadmap>.<Entry>, importing
    Mathlib and the Tau Ceti modules it uses, as the files of TauCetiRoadmap do."""
    ns = f"TauCetiRoadmap.{root}.{plan.name}"
    path = statement_file(plan.stem)
    imports, bodies, seen = [], [], set()

    def take(p):
        if p in seen:
            return
        seen.add(p)
        text = p.read_text(encoding="utf-8")
        text = re.sub(r"\A/-.*?-/\s*", "", text, flags=re.S)          # the copyright header
        text = re.sub(r"^/-!.*?-/\s*", "", text, flags=re.S | re.M)     # module docstrings
        body = []
        for line in text.split("\n"):
            m = re.match(r"^(?:public )?import (\S+)", line)
            if m:
                mod = m.group(1)
                if mod.startswith("ModernMath."):
                    take(LEAN / (mod.replace(".", "/") + ".lean"))
                elif mod.startswith("Mathlib"):
                    imports.insert(0, "Mathlib") if "Mathlib" not in imports else None
                elif mod not in imports:
                    imports.append(mod)
                continue
            if re.match(r"^\s*module\s*$", line) or re.match(r"^\s*(@\[[^\]]*\]\s*)?public section\s*$", line):
                continue
            body.append(line)
        bodies.append("\n".join(body).strip("\n"))

    if path:
        take(path)
    text = "\n\n".join(bodies)
    text = re.sub(r"\bnamespace ModernMath\b", f"namespace {ns}", text)
    text = re.sub(r"\bend ModernMath\b", f"end {ns}", text)
    text = re.sub(r"\bModernMath\.(?=[A-Za-z_])", f"{ns}.", text)

    def label(m):
        w = plan.where.get(lib.canon(m.group(1)))
        return f"`{m.group(1)}` (§{w[1:]})" if w and w.startswith("§") else m.group(0)
    text = re.sub(r"`((?:def|thm|prop|lem|cor|ex):[^`]+)`", label, text)
    head = ["/-", "Copyright (c) 2026 The Tau Ceti contributors. All rights reserved.",
            "Released under Apache 2.0 license as described in the file LICENSE.", "-/"]
    imports = imports or ["Mathlib"]
    doc = ["/-!", f"# {site_map.untex(plan.title)}: target signatures", "", NOTE]
    if path:
        doc += ["", f"The statements are those of `{path.relative_to(ROOT).as_posix()}` in ModernMath",
                f"(<{layout.REPO}>), with the ModernMath definitions they use written in place."]
    else:
        doc += ["", "The ModernMath page has no Lean statements yet, so no signatures are suggested."]
    doc += ["-/"]
    return "\n".join(head + [f"import {m}" for m in imports] + [""] + doc
                     + ([""] + [text] if text else [])).rstrip() + "\n"


# --------------------------------------------------------------------------- checking

def inventory_problems(sources, folder=None):
    """Check every extraction shard: formal.data() merges them and keeps only one pin."""
    problems = {}
    folder = Path(folder) if folder is not None else formal.FORMAL / "data"
    for path in sorted(folder.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if (not isinstance(data, dict) or not isinstance(data.get("source"), str)
                or not isinstance(data.get("commit"), str)
                or not isinstance(data.get("declarations"), dict)
                or not all(isinstance(k, str) and isinstance(v, dict)
                           for k, v in data.get("declarations", {}).items())):
            raise ValueError(f"{path}: expected source, commit and a declaration mapping")
        for decl, info in data["declarations"].items():
            if ("axioms" in info and (not isinstance(info["axioms"], list)
                                      or not all(isinstance(a, str) for a in info["axioms"]))):
                raise ValueError(f"{path}, {decl}: axioms must be a list of strings")
            if "exported" in info and not isinstance(info["exported"], bool):
                raise ValueError(f"{path}, {decl}: exported must be a boolean")
        source = data["source"]
        if source in SUPPLIERS and data.get("commit") != sources.get(source, {}).get("commit"):
            problems.setdefault(source, []).append(f"{path.name}: extraction commit "
                                                  f"{data.get('commit')} differs from the source pin")
    return problems


def supplier_problems(lib, link):
    """Mechanical evidence required of a covering external declaration contract.

    The match and check date are reviewed metadata. Inventories are trusted repository
    inputs; their consistency is checked here, but this is not Lean proof certification.
    """
    source = link.get("source")
    spec, data = lib.sources.get(source, {}), lib.data.get(source, {})
    problems = list(getattr(lib, "source_data_problems", {}).get(source, []))
    if source not in SUPPLIERS or link.get("match") not in SUPPLIED:
        problems.append("not a covering Mathlib or Tau Ceti contract")
    if spec.get("kind") != "lean" or not re.fullmatch(r"[0-9a-f]{40}", str(spec.get("commit", ""))):
        problems.append("source is not pinned to a Lean library commit")
    if not data or data.get("commit") != spec.get("commit"):
        problems.append("declaration inventory does not match the source pin")
    checked = str(link.get("checked", ""))
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", checked):
            raise ValueError
        if date.fromisoformat(checked) > date.today():
            problems.append(f"checked date {checked} is in the future")
    except ValueError:
        problems.append("missing or invalid checked date (YYYY-MM-DD)")
    decls = link.get("decls")
    if not isinstance(decls, list) or not decls or not all(isinstance(d, str) and d for d in decls):
        problems.append("contract has no nonempty declaration list")
        decls = []
    for decl in decls:
        info = data.get("declarations", {}).get(decl)
        if not isinstance(info, dict) or not info:
            problems.append(f"{decl} is not located in the pinned inventory")
        elif (not isinstance(info.get("axioms", []), list)
              or not all(isinstance(a, str) for a in info.get("axioms", []))
              or "exported" in info and not isinstance(info["exported"], bool)):
            problems.append(f"{decl} has malformed axiom or visibility evidence")
        elif "axioms" not in info:
            # The same rule for every supplier: without the axioms Lean reports
            # (#print axioms, formal/lean/Extract.lean) nothing shows that the declaration
            # rests only on the standard ones.
            problems.append(f"{decl} has no axiom audit (#print axioms) in the pinned inventory")
        elif not (isinstance(info.get("file"), str) and info["file"]
                  and type(info.get("line")) is int and info["line"] > 0):
            problems.append(f"{decl} has no source location in the pinned inventory")
        elif info.get("exported") is False:
            problems.append(f"{decl} is private to its file")
        elif "sorryAx" in info.get("axioms", []) or info.get("lean_kind", info.get("kind")) == "axiom":
            problems.append(f"{decl} is an axiom or depends on sorryAx")
        elif set(info.get("axioms", [])) - STANDARD_AXIOMS:
            problems.append(f"{decl} depends on axioms beyond Lean's standard ones: "
                            + ", ".join(sorted(set(info["axioms"]) - STANDARD_AXIOMS)))
    if source == "tauceti" and spec.get("mathlib") and spec["mathlib"] != lib.sources.get("mathlib", {}).get("commit"):
        problems.append("Tau Ceti and Mathlib pins are incompatible")
    return problems


def cycles(graph):
    """Deterministic cycle witnesses, using an iterative DFS (including self-edges)."""
    state, found = {}, []
    for start in sorted(graph):
        if state.get(start):
            continue
        stack, path, positions = [(start, iter(sorted(graph[start])))], [start], {start: 0}
        state[start] = 1
        while stack:
            node, edges = stack[-1]
            nxt = next(edges, None)
            if nxt is None:
                state[node] = 2
                stack.pop()
                path.pop()
                positions.pop(node)
            elif state.get(nxt) == 1:
                found.append(path[positions[nxt]:] + [nxt])
            elif not state.get(nxt):
                state[nxt] = 1
                positions[nxt] = len(path)
                path.append(nxt)
                stack.append((nxt, iter(sorted(graph.get(nxt, [])))))
    return found


def analyse_dependencies(lib, stems):
    """The transitive graph of whole entries needed by the selected roadmaps.

    Follow raw statement AND proof needs, including references through prose. When an
    unsupplied dependency belongs to another entry, include that entry's targets too:
    the exporter writes whole entries. Only verified declaration contracts are leaves.
    This graph is independent of which sub-area directories will actually be written.
    """
    graph, required, problems, suppliers, todo = {}, set(), [], {}, []

    def add_entry(stem):
        if stem in required:
            return
        required.add(stem)
        plan = lib.plan(stem)
        for g in plan.layers:
            for item in g["items"]:
                if item["role"] in ("target", "supplied"):
                    if item["label"]:
                        todo.append(lib.canon(item["label"]))
                    else:
                        problems.append(f"{stem}: unlabelled target cannot be validated")
        # A target omitted from MyST must not disappear from the validation graph.
        for label, statement in lib.statements.items():
            if statement["file"] == stem and (statement["kind"] in TARGETS
                    or statement["kind"] == "example" and label in lib.used):
                todo.append(label)

    for stem in stems:
        add_entry(stem)
    while todo:
        label = lib.canon(todo.pop())
        if label in graph:
            continue
        graph[label] = set()
        owner = lib.owner(label)
        if owner not in lib.subarea:
            problems.append(f"unresolved dependency {label}: no roadmap owns this label")
            continue
        for link in lib.links.get(label, []):
            if link["source"] in SUPPLIERS and link["match"] in SUPPLIED:
                problems += [f"{label}: unverified supplier contract: {p}"
                             for p in supplier_problems(lib, link)]
        links = lib.supplied(label)
        if links:
            suppliers[label] = links
            continue
        add_entry(owner)
        plan = lib.plan(owner)
        if label in lib.statements:
            if label not in plan.where:
                problems.append(f"{owner}: {label} has no location in the exported roadmap")
            deps = lib.raw_needs(label)
        elif label in lib.section_entry:   # what the roadmap holds, its prose included
            deps = [it["label"] for g in plan.layers for it in g["items"]
                    if it["role"] in ("target", "supplied", "prose") and it["label"]]
        elif label in lib.subsection:   # every part of it, if it was divided, and its prose
            deps = [it["label"] for g in plan.layers for it in g["items"]
                    if it.get("group", g["label"]) == label
                    and it["role"] in ("target", "supplied", "prose") and it["label"]]
            if label not in plan.where:
                problems.append(f"{owner}: {label} has no layer in the exported roadmap")
        else:  # A table has no proof dependencies; its owner must still be exported.
            deps = []
            if label not in plan.where:
                problems.append(f"{owner}: {label} has no location in the exported roadmap")
        graph[label] = {lib.canon(d) for d in deps}
        todo.extend(sorted(graph[label], reverse=True))
    for cycle in cycles(graph):
        problems.append("a global cycle of needs: " + " -> ".join(
            f"{lib.owner(label)} [{label}]" for label in cycle))
    return dict(graph=graph, stems=[s for s in lib.subarea if s in required],
                problems=list(dict.fromkeys(problems)), suppliers=suppliers)

ORDER = ["# Roadmap:", "## Conventions", "## Layer 1:", "## Scope and ownership",
         "## Exact supplier contracts", "## Provenance", "## References"]
TIMELESS = re.compile(r"\b(optional(ly)?|deferred|upstream|later PR)\b", re.I)


def parse_needs(line):
    """The references of a *Needs:* paragraph: [(roadmap or None, [ids])], where None is the
    roadmap itself, ids are "§2.3" or "Layer 2", and an empty list means a whole roadmap;
    Mathlib and Tau Ceti are left out, as they create no dependency."""
    out = []
    for part in line.rstrip(".").split("; "):
        part = part.strip()
        if not part or any(part == name or part.startswith(name + " ")
                           for name in SUPPLIERS.values()):
            continue
        if part.startswith(("§", "Layer")):
            out.append((None, [x.strip() for x in part.split(", ")]))
        else:
            name, _, rest = part.partition(" ")
            out.append((name, [x.strip() for x in rest.split(", ")] if rest else []))
    return out


def check(root, *, strict=False, other_roots=(), supplier_declarations=(), parsed=None, graph=None):
    """Check one or several export trees as a single graph, including cross-area edges.

    Partial mode permits unresolved external roadmaps. Strict mode rejects them and
    requires evidence for explicit library declarations, as supplied by Library.
    Only these explicit roots are read; stale sibling exports cannot satisfy a need.
    In both modes a reference must name a section, or a layer that has sections, and a
    section may not need one of a later layer of its own roadmap (a gap); a roadmap named
    without a section or a layer is a problem too, as Tau Ceti's tooling reads no
    dependency from it (it is still read here as every section, for the cycles).
    parsed and graph, if given, receive what was read: the sections, layers and *Needs:*
    values of each roadmap, and the graph of sections.
    """
    problems, sections, layers, needs, readmes, paths, values = [], {}, {}, {}, {}, {}, {}
    seen_paths, subareas = set(), {}
    for scope in (Path(root), *(Path(p) for p in other_roots)):
        if not scope.is_dir():
            problems.append(f"{scope}: no such roadmap directory")
            continue
        for path in sorted(scope.rglob("README.md")):
            if (path.parent / "metadata.toml").exists():
                # the sub-area index, not an entry roadmap; but a roadmap of Tau Ceti all
                # the same, whose id must be unique over every roadmap (roadmap_ids.py)
                if path.resolve() not in seen_paths:
                    seen_paths.add(path.resolve())
                    subareas.setdefault(path.parent.name, []).append(path)
                continue
            if path.resolve() in seen_paths:
                continue
            seen_paths.add(path.resolve())
            name = path.parent.name
            if name in readmes:
                problems.append(f"duplicate roadmap name {name}: {paths[name]} and {path}")
                continue
            paths[name] = path
            readmes[name] = path.read_text(encoding="utf-8")
    for name, found in subareas.items():
        if len(found) > 1:
            problems.append(f"duplicate roadmap name {name}: the sub-areas "
                            + " and ".join(str(p.parent) for p in found))
        if name in paths:
            problems.append(f"the sub-area {found[0].parent} and the roadmap {paths[name].parent} are "
                            f"both named {name}, but a Tau Ceti id names one roadmap only")
    if strict and not readmes:
        problems.append("no entry roadmaps to validate")
    verified = set(supplier_declarations)
    for name, text in readmes.items():
        sections[name], layers[name] = [], set()
        at = [text.find("\n" + h) if i else text.find(h) for i, h in enumerate(ORDER)]
        if any(a < 0 for a in at) or at != sorted(at):
            problems.append(f"{name}: the parts of the README are not {', '.join(ORDER)}, in order")
        for m in TIMELESS.finditer(text):
            line = text[:m.start()].count("\n") + 1
            problems.append(f"{name}/README.md:{line}: wording that is not timeless: {m.group(0)!r}")
        # A Needs paragraph may wrap across physical lines. Every sentence in the
        # paragraph is a dependency; folding must not drop its continuation.
        logical = []
        for line in text.split("\n"):
            if (logical and logical[-1].startswith("*Needs:*") and line.strip()
                    and not line.startswith(("#", "*Needs:*", "```", "~~~"))):
                logical[-1] += " " + line.strip()
            else:
                logical.append(line)
        cur, layer, fence = None, None, None
        for line in logical:
            code = re.match(r"^\s*(`{3,}|~{3,})", line)
            if code:
                token = code.group(1)
                if fence is None:
                    fence = token
                elif token[0] == fence[0] and len(token) >= len(fence):
                    fence = None
                continue
            if fence:
                continue
            if line.startswith("## "):
                cur, layer = None, None
                h = re.match(r"^## Layer (\d+):", line)
                if h:
                    layer = h.group(1)
                    if layer in layers[name]:
                        problems.append(f"{name}: duplicate layer {layer}")
                    layers[name].add(layer)
            if line.startswith("### "):
                cur = None
                h = re.match(r"^### (\d+\.\d+) ", line)
                if h:
                    cur = h.group(1)
                    if cur in sections[name]:
                        problems.append(f"{name}: duplicate section {cur}")
                    sections[name].append(cur)
                    if cur.split(".")[0] != layer:
                        problems.append(f"{name} §{cur}: section is outside its layer")
            if not line.startswith("*Needs:*"):
                continue
            if not cur:
                if strict:
                    problems.append(f"{name}: a Needs paragraph is outside a numbered section")
                continue
            key = (name, cur)
            value = line[len("*Needs:*"):].strip()
            needs.setdefault(key, []).extend(parse_needs(value))
            values.setdefault(key, []).append(value)
            if strict:
                if not value.rstrip("."):
                    problems.append(f"{name} §{cur}: empty Needs paragraph")
                for part in value.rstrip(".").split("; "):
                    part = part.strip()
                    for source, display in SUPPLIERS.items():
                        if part == display:
                            break  # the ambient library, not a declaration contract
                        if not part.startswith(display + " "):
                            continue
                        rest = part[len(display) + 1:]
                        if not re.fullmatch(r"`[^`]+`(?:, `[^`]+`)*", rest):
                            problems.append(f"{name} §{cur}: malformed supplier reference {part!r}")
                        for decl in re.findall(r"`([^`]+)`", rest):
                            if (source, decl) not in verified:
                                problems.append(f"{name} §{cur}: unverified supplier {display} `{decl}`")
                        break
        if strict:
            for sec in sections[name]:
                if (name, sec) not in needs:
                    problems.append(f"{name} §{sec}: missing Needs paragraph")

    def expand(name, ids):
        own = sections[name]
        if not ids:
            return [(name, s) for s in own]
        out = []
        for ref in ids:
            if re.fullmatch(r"§\d+\.\d+", ref):
                out.append((name, ref[1:]))
            elif re.fullmatch(r"Layer \d+", ref):
                out += [(name, s) for s in own if s.split(".")[0] == ref.split()[1]]
        return out

    edges = {(name, sec): set() for name, secs in sections.items() for sec in secs}
    for (name, sec), refs in needs.items():
        for other, ids in refs:
            target = other or name
            if other and not ids:
                problems.append(f"{name} §{sec}: names the roadmap {other} without a section or a "
                                "layer, from which Tau Ceti's tooling reads no dependency")
            if target not in sections:
                if strict:
                    problems.append(f"{name} §{sec}: unresolved external roadmap {target}"
                                    + (" " + ", ".join(ids) if ids else ""))
                continue
            for ref in ids:
                layer = re.fullmatch(r"Layer (\d+)", ref)
                if layer and layer.group(1) in layers[target] and not any(
                        s.split(".")[0] == layer.group(1) for s in sections[target]):
                    problems.append(f"{name} §{sec}: needs {target} {ref}, which has no sections")
                elif not ((ref.startswith("§") and ref[1:] in sections[target])
                          or (layer and layer.group(1) in layers[target])):
                    problems.append(f"{name} §{sec}: needs {target} {ref}, which does not exist")
                elif target == name and section_key(ref)[0] > section_key(sec)[0]:
                    problems.append(f"{name} §{sec}: needs {ref}, of a later layer (a gap)")
            edges[(name, sec)].update(expand(target, ids))
    for cycle in cycles(edges):
        problems.append("a cycle of needs: " + " -> ".join(f"{n} §{s}" for n, s in cycle))
    if parsed is not None:
        parsed.update(sections=sections, layers=layers, needs=values)
    if graph is not None:
        graph.update(edges)
    return list(dict.fromkeys(problems))


def tauceti_ids(folder):
    """What a checkout of TauCetiRoadmap already names, as its roadmap_ids.py reads it: a
    roadmap is a directory under TauCetiRoadmap/ or Completed/ that holds a README.md, its
    id is the `id` of its metadata.toml or else the directory's name, and a bare word that
    is one roadmap's id and another's directory name is ambiguous; so both count. With the
    commits of Mathlib and Tau Ceti that its lake-manifest.json pins, and its HEAD."""
    folder = Path(folder)
    ids = {}
    for top in ("TauCetiRoadmap", "Completed"):
        base = folder / top
        if not base.is_dir():
            continue
        for readme in sorted(base.rglob("README.md")):
            d = readme.parent
            if d == base:
                continue
            names = {d.name}
            meta = d / "metadata.toml"
            if meta.is_file():
                try:   # as roadmap_ids.py reads it: the top-level `id`, a well-formed one
                    ident = tomllib.loads(meta.read_text(encoding="utf-8")).get("id")
                except (tomllib.TOMLDecodeError, UnicodeDecodeError):
                    ident = None
                if isinstance(ident, str) and re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", ident):
                    names.add(ident)
            for n in names:
                ids.setdefault(n, []).append(d.relative_to(folder).as_posix())
    pins = {}
    manifest = folder / "lake-manifest.json"
    if manifest.is_file():
        for p in json.loads(manifest.read_text(encoding="utf-8")).get("packages", []):
            key = {"mathlib": "mathlib", "tauceti": "tauceti"}.get(str(p.get("name", "")).lower())
            if key:
                pins[key] = p.get("rev")
    # The HEAD of the checkout itself, never that of a repository enclosing it (git looks
    # upwards past a .git it cannot read); None when there is none, or no git to ask.
    head = None
    if (folder / ".git").exists():
        try:
            r = subprocess.run(["git", "-C", str(folder), "rev-parse", "--show-toplevel", "HEAD"],
                               capture_output=True, text=True)
            top, commit = r.stdout.splitlines() if r.returncode == 0 else (None, None)
            if top and os.path.samefile(top, folder):
                head = commit
        except (OSError, ValueError):
            pass
    return dict(ids=ids, pins=pins, head=head)


def supplier_refs(value):
    """The declarations a *Needs:* value cites: {(library display name, declaration)}."""
    out = set()
    for part in value.rstrip(".").split("; "):
        part = part.strip()
        for display in SUPPLIERS.values():
            if part.startswith(display + " "):
                out |= {(display, d) for d in re.findall(r"`([^`]+)`", part[len(display) + 1:])}
    return out


def expected_needs(lib, plan, label, layer, holder=None):
    """What the *Needs:* paragraph of a section must cite, read from the source graph alone
    and not from the Writer: the sections (and layers, for a subsection or a whole roadmap)
    {(roadmap or None for this one, id)}, the covering contracts of the supplied statements
    {label: [{(library, declaration)}, ...]}, and the needs that no section can stand for.
    A subsection, or a roadmap as a whole, is what it holds (held): its layers with
    sections, its supplied statements, and what its prose needs; the subsection holding the
    section (holder), or its own roadmap, would make the section need itself."""
    refs, libs, problems, opened = set(), {}, [], set()
    if holder is None:
        holder = next((it.get("group") for g in plan.layers for it in g["items"]
                       if it["label"] == label), None)

    def cite(u):
        role = lib.role(u)
        if role == "supplied":
            libs[u] = [{(SUPPLIERS[l["source"]], d) for d in l["decls"]} for l in lib.supplied(u)]
            return
        owner = lib.owner(u)
        if role is None or owner not in lib.subarea:
            problems.append(f"{label} needs {u}, which no roadmap of the sub-areas owns")
            return
        other = lib.plan(owner)
        name = None if owner == plan.stem else other.name
        if role in ("entry", "layer"):
            if name is None and (role == "entry" or u == holder):
                problems.append(f"{label} needs {u}, the {'roadmap' if role == 'entry' else 'subsection'}"
                                " holding it, so it would need itself; cite what it needs instead")
                return
            if u in opened:
                return
            opened.add(u)
            ids, items = held(lib, other, u)
            refs.update((name, i) for i in ids)
            inner = {it["label"] for it in items if it["role"] in ("target", "supplied") and it["label"]}
            for it in items:
                if it["label"] and it["role"] == "supplied":
                    cite(it["label"])
                elif it["label"] and it["role"] == "prose":
                    for t in lib.terminals(it["label"]):
                        if t not in inner:
                            cite(t)
        elif role == "target" and (other.where.get(u) or "").startswith("§"):
            refs.add((name, other.where[u]))
        else:
            problems.append(f"{label} needs {u}, which is no section of {other.name}")
    for u in lib.terminals(label):
        cite(u)
    return {r for r in refs if r != (None, f"Layer {layer}")}, libs, problems


def coverage_problems(lib, plans, parsed):
    """Compare the *Needs:* paragraph of every exported section, as check read it, with what
    its statement needs in the source graph, prose seen through: a need that the paragraph
    omits, or a reference that the statement does not need, is a problem."""
    problems = []
    for plan in plans:
        if plan.name not in parsed.get("sections", {}):
            problems.append(f"{plan.name}: its README was not read, so its needs are unchecked")
            continue
        for g in plan.layers:
            for it in g["items"]:
                if it["role"] != "target" or not it["label"]:
                    continue
                at = f"{plan.name} §{it['id']}"
                values = parsed["needs"].get((plan.name, it["id"]))
                if values is None:
                    problems.append(f"{at}: no Needs paragraph to compare with {it['label']}")
                    continue
                want, libs, found = expected_needs(lib, plan, it["label"], g["n"], it.get("group"))
                problems += [f"{at}: {p}" for p in found]
                got, decls = set(), set()
                for value in values:
                    for other, ids in parse_needs(value):
                        got |= {(other, i) for i in ids} if ids else {(other, None)}
                    decls |= supplier_refs(value)
                show = lambda r: " ".join(x for x in r if x) or "a roadmap"  # noqa: E731
                for r in sorted(want - got, key=str):
                    problems.append(f"{at}: its Needs omit {show(r)}, which {it['label']} needs")
                for r in sorted(got - want, key=str):
                    problems.append(f"{at}: its Needs cite {show(r)}, which {it['label']} does not need")
                allowed = set()
                for u, contracts in libs.items():
                    if not any(c <= decls for c in contracts):
                        problems.append(f"{at}: its Needs omit the declarations that supply {u}")
                    allowed |= set().union(*contracts) if contracts else set()
                for display, d in sorted(decls - allowed):
                    problems.append(f"{at}: its Needs cite {display} `{d}`, which {it['label']} does not need")
    return problems


# --------------------------------------------------------------------------- the sub-area

def export(lib, code, stems, name, out, exported=None):
    title = lib.strands[code][0]
    root = out / name
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)
    exported = set(stems) if exported is None else set(exported)
    notes, missing, written = [], {}, []
    for stem in stems:
        plan = lib.plan(stem)
        w = Writer(lib, plan, exported)
        readme = w.readme()
        d = root / plan.name
        d.mkdir()
        (d / "README.md").write_text(readme, encoding="utf-8", newline="\n")
        (d / "Suggested.lean").write_text(suggested(lib, plan, name), encoding="utf-8", newline="\n")
        notes += plan.notes
        for m in w.missing:
            missing.setdefault(m, []).append(plan.name)
        written.append((plan, w))
    (root / "metadata.toml").write_text(f'topic = "{TOPIC[code]}"\ncore = true\n',
                                        encoding="utf-8", newline="\n")
    (root / "README.md").write_text(index(lib, code, title, name, written), encoding="utf-8",
                                    newline="\n")
    return notes, missing, written


def index(lib, code, title, name, written):
    part = layout.part_of(written[0][0].stem) if written else ""
    area = part.split("-")[0] + "-XX" if part else ""
    out = [f"# Roadmap: {title}", "",
           f"**Summary.** The sub-area {code} *{title}* of the area {area} "
           f"*{lib.msc_title.get(area, '')}* of MSC2020: a family of roadmaps, one for each "
           "topic, in build order. Each subdirectory is a self-contained roadmap (a definitive "
           "`README.md` and a `Suggested.lean` of target signatures); this page is the index.", "",
           "## The roadmaps", ""]
    for plan, w in written:
        heads = plan.opening.split("\n\n")[0] if plan.opening else ""
        first = re.split(r"(?<=[.!?])\s", w.text(heads).replace("\n", " "), maxsplit=1)[0]
        out.append(f"- [**{w.text(plan.title)}**]({plan.name}/README.md): {first}")
    conv = conventions(part) if part else ""
    if conv:
        out += ["", "## Conventions", "", written[0][1].text(conv)]
    return "\n".join(out).rstrip() + "\n"


def closure(lib, stems, code=None):
    """Entry closure in document order: one strand, or all strands when code is None."""
    if code is None:
        return analyse_dependencies(lib, stems)["stems"]
    want, todo = set(stems), list(stems)
    while todo:
        stem = todo.pop()
        for s in lib.src["statements"]:
            if s["file"] != stem:
                continue
            for u in lib.needs(s["label"]):
                other = lib.owner(u)   # a statement, or a subsection, entry or table
                if (other and other not in want and lib.subarea.get(other) == code
                        and not lib.supplied(u)):
                    want.add(other)
                    todo.append(other)
    return [s for s in lib.strands[code][1] if s in want]


def renamed_on_windows(path):
    """Why Windows would write a path elsewhere than its name says, or None: it drops a
    trailing dot or space of a name ("SetTheory." is SetTheory), and a device or verbatim
    prefix (\\\\?\\, \\\\.\\) takes a path past the normalisation by which report_conflict
    compares it with the export."""
    if os.name != "nt":
        return None
    s = str(path).replace("/", "\\")
    if s.startswith(("\\\\?\\", "\\\\.\\")):
        return "a device or verbatim prefix is not accepted"
    p = Path(s)
    for part in p.parts[1 if p.anchor else 0:]:
        if part not in (".", "..") and part.endswith((".", " ")):
            return f"Windows writes the name {part!r} without its trailing dot or space"
    return None


def report_conflict(report, out, names):
    """Whether a report at this path could not be written as a file, or would overwrite,
    hold or remove an export: the reasons --report is refused. Read before the export, and
    again after it, when its directories exist."""
    path = report.resolve()
    outs = [(out / name).resolve() for name in names]
    return (path.exists() and not path.is_file()
            or any(p.exists() and not p.is_dir() for p in path.parents)
            or any(path == o or path.is_relative_to(o) for o in outs)
            or any(o.is_relative_to(path) for o in outs + [out.resolve()]))


def run(a, ap):
    lib = Library()
    if a.list:
        for code, (title, stems) in lib.strands.items():
            print(f"{code}  {TOPIC.get(code, '?'):8} {title} ({len(stems)} entries)")
        return 0
    if a.subarea not in lib.strands:
        ap.error(f"{a.subarea!r} holds no entries; see --list")
    stems = lib.strands[a.subarea][1]
    if a.entries:
        by_slug = {layout.unnumbered(s.split("/")[1]): s for s in stems}
        chosen = []
        for entry in a.entries:
            stem = entry if entry in stems else by_slug.get(layout.unnumbered(entry.split("/")[-1]))
            if stem is None:
                ap.error(f"{entry} is not an entry of {a.subarea}")
            chosen.append(stem)
        stems = [s for s in stems if s in chosen]
    analysis = analyse_dependencies(lib, stems) if a.strict else None
    if a.with_dependencies:
        stems = analysis["stems"] if a.strict else closure(lib, stems, a.subarea)
    # An entry with nothing to formalise is no roadmap: it is reported, not written.
    left_out = [s for s in stems if lib.nothing_to_formalise(s)]
    stems = [s for s in stems if s not in left_out]
    required = [s for s in analysis["stems"] if not lib.nothing_to_formalise(s)] if analysis else None
    exported = set(stems)
    groups = {code: [s for s in entries if s in exported]
              for code, (_, entries) in lib.strands.items()
              if any(s in exported for s in entries)}
    names = {code: a.name if code == a.subarea and a.name
             else subarea_name(code, lib.strands[code][0]) for code in groups}
    # The directory of the requested sub-area is an export's even if this run writes none.
    own = a.name or subarea_name(a.subarea, lib.strands[a.subarea][0])
    directories = {*names.values(), own}
    for code, name in names.items():
        if code not in TOPIC:
            ap.error(f"{code} has no arXiv topic in TOPIC; add one")
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", name):
            # Tau Ceti's roadmap ids (roadmap_ids.py): a letter followed by letters and digits.
            ap.error("--name must be a letter followed by letters and digits, as a Tau Ceti roadmap id")
    if len(set(names.values())) != len(names):
        ap.error("top-level roadmap names collide; choose a different --name")
    if len({lib.name[s] for s in stems}) != len(stems):
        ap.error("entry roadmap names collide; disambiguate their names before exporting")
    clash = sorted(set(names.values()) & {lib.name[s] for s in stems})
    if clash:
        # Tau Ceti's ids are unique over every roadmap, a sub-area's included.
        ap.error(f"{', '.join(clash)} would name both a sub-area and one of the roadmaps; choose "
                 "a different --name for the requested sub-area, or disambiguate the entry's name")
    for flag, path in (("--out", a.out), ("--report", a.report)):
        why = path and renamed_on_windows(path)
        if why:
            ap.error(f"{flag} {path}: {why}; name it as it is to be written")
    if a.out.exists() and not a.out.is_dir():
        ap.error("--out must be a directory")
    if a.report and report_conflict(a.report, a.out, directories):
        # Everything that could make the report unwritable, or make it overwrite or remove
        # an export, is refused here, before any export directory is touched.
        ap.error("--report must be a file outside the exported roadmap directories, "
                 "whose parent directories are directories")
    tauceti = None
    if a.tauceti_roadmap:
        if not (a.tauceti_roadmap / "TauCetiRoadmap").is_dir():
            ap.error("--tauceti-roadmap must be a checkout of TauCetiRoadmap")
        tauceti = tauceti_ids(a.tauceti_roadmap)

    notes, missing, written, roots = [], {}, [], []
    for code, entries in groups.items():
        ns, ms, ws = export(lib, code, entries, names[code], a.out, exported=exported)
        notes += ns
        for stem, users in ms.items():
            missing.setdefault(stem, []).extend(users)
        written += ws
        roots.append(a.out / names[code])
        count = sum(1 for p, _ in ws for g in p.layers for it in g["items"] if it["role"] == "target")
        print(f"Wrote {roots[-1]}: {len(ws)} roadmaps, {count} sections, "
              f"{sum(len(w.supplier) for _, w in ws)} supplied statements.")
    for stem in left_out:
        print(f"  left out: {lib.name[stem]} ({stem}): nothing to formalise, "
              f"{len(supplied_by(lib, stem))} supplied statements")
    if not roots:
        print("Nothing to export: no selected entry has a definition or a result to formalise.")
        if (a.out / own).exists():
            print(f"  note: {a.out / own} is of an earlier export; it is left as it is")
    suppliers = {label: links for _, w in written for label, links in w.supplier.items()}
    suppliers.update((label, lib.supplied(label)) for s in left_out for label in supplied_by(lib, s))
    if analysis:
        suppliers.update(analysis["suppliers"])
    declarations = {(link["source"], decl) for links in suppliers.values()
                    for link in links for decl in link["decls"]}
    parsed = {}
    problems = check(roots[0], strict=a.strict, other_roots=roots[1:],
                     supplier_declarations=declarations, parsed=parsed) if roots else []
    # The Needs paragraphs as written, against the source graph (both modes).
    problems += coverage_problems(lib, [p for p, _ in written], parsed)
    if tauceti is not None:
        ours = list(names.values()) + [p.name for p, _ in written]
        problems += [f"the roadmap name {n} is taken in TauCetiRoadmap by {', '.join(tauceti['ids'][n])}"
                     for n in ours if n in tauceti["ids"]]
        pins = {k: v for k, v in tauceti["pins"].items()
                if v and v != lib.sources.get(k, {}).get("commit")}
        if pins:
            notes.append("TauCetiRoadmap builds against " + ", ".join(
                f"{SUPPLIERS[k]} {v} (the contracts here are verified against "
                f"{lib.sources.get(k, {}).get('commit')})" for k, v in sorted(pins.items()))
                + ": recheck the supplier declarations and the imports of Suggested.lean there")
    required_missing = sorted(set(required) - exported) if analysis else sorted(missing)
    if analysis:
        problems += analysis["problems"]
        problems += [f"unresolved dependency: {lib.name[s]} ({s}) is required by the global "
                     "source graph but is not in this export" for s in required_missing]
    problems = list(dict.fromkeys(problems))
    for note in dict.fromkeys(notes):
        print("  note: " + note)
    for problem in problems:
        print("  problem: " + problem)
    for stem, users in sorted(missing.items()):
        print(f"  unresolved: needs {lib.name[stem]} ({stem}), not in this export, from: "
              + ", ".join(sorted(set(users))))
    if missing or required_missing:
        print("  Use --strict --with-dependencies to export the global entry closure, or add "
              "reviewed covering links backed by the pinned Mathlib/Tau Ceti inventories.")
    n = sum(1 for p, _ in written for g in p.layers for it in g["items"] if it["role"] == "target")
    counts = dict(roadmaps=len(written), left_out=len(left_out), subareas=len(groups), sections=n,
                  supplied_occurrences=sum(len(w.supplier) for _, w in written),
                  verified_supplier_labels=len(suppliers), unresolved_entries=len(required_missing),
                  problems=len(problems))
    if analysis:
        counts.update(required_roadmaps=len(required), source_nodes=len(analysis["graph"]),
                      source_edges=sum(len(v) for v in analysis["graph"].values()))
        print(f"Strict global validation: {len(written)} exported roadmaps; "
              f"{counts['required_roadmaps']} required roadmaps; {len(suppliers)} verified supplier "
              f"labels; {len(required_missing)} unresolved entries; {len(problems)} problems.")
    else:
        print(f"Partial validation: {len(problems)} problems inside the export; "
              f"{len(required_missing)} unresolved external entries. Global completeness is not checked.")
    if a.report:
        def evidence(source, decl):
            info = lib.data.get(source, {}).get("declarations", {}).get(decl, {})
            return dict(file=info.get("file"), line=info.get("line"),
                        axioms=info.get("axioms"))  # a supplier always has its axioms recorded
        report = dict(format=1, mode="strict-global" if a.strict else "partial",
                      valid=not problems, counts=counts, exported=stems,
                      left_out=[dict(entry=s, name=lib.name[s], supplied=supplied_by(lib, s))
                                for s in left_out],
                      required=required,
                      unresolved=required_missing, problems=problems, notes=list(dict.fromkeys(notes)),
                      advisories=[x for p, _ in written for x in p.advisories],
                      suppliers={label: [dict(source=l["source"], match=l["match"], decls=l["decls"],
                                               checked=l["checked"], commit=lib.sources[l["source"]]["commit"],
                                               evidence={d: evidence(l["source"], d) for d in l["decls"]})
                                         for l in links] for label, links in sorted(suppliers.items())})
        if tauceti is not None:
            report["tauceti_roadmap"] = dict(head=tauceti["head"], pins=tauceti["pins"])
        if report_conflict(a.report, a.out, directories):
            # The export's directories exist now, so a name that only comes to stand for one
            # of them once it exists (a short name such as SETTHE~1, a link) resolves to it.
            ap.error("--report resolves into the export now that it is written: the export "
                     "is written, the report is not")
        a.report.parent.mkdir(parents=True, exist_ok=True)
        a.report.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8",
                            newline="\n")
    print('Read every file before proposing it (LEAN-PLAN.md, "Proposing a roadmap"). '
          'Suggested.lean has not been compiled by this tool.')
    return 1 if problems else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("subarea", nargs="?", help="a sub-area of MSC2020 that holds entries, such as 03Exx")
    ap.add_argument("--list", action="store_true", help="list the sub-areas and their entries")
    ap.add_argument("--entries", nargs="+", metavar="STEM",
                    help="export only these entries of the sub-area (stems, or their names without numbers)")
    ap.add_argument("--with-dependencies", action="store_true",
                    help="add needed entries of this sub-area, or of ALL sub-areas with --strict")
    ap.add_argument("--strict", action="store_true",
                    help="validate the global dependency graph and fail on unresolved or unverified needs")
    ap.add_argument("--name", help="directory name for the requested sub-area (others keep their default names)")
    ap.add_argument("--out", type=Path, default=OUT, help=f"where to write (default {OUT.relative_to(ROOT)})")
    ap.add_argument("--report", type=Path, help="write JSON outside the exported sub-area directories, including on validation failure")
    ap.add_argument("--tauceti-roadmap", type=Path, metavar="DIR",
                    help="a checkout of TauCetiRoadmap: names it already uses are problems")
    a = ap.parse_args(argv)
    try:
        return run(a, ap)
    except (OSError, ValueError) as exc:
        print(f"roadmap.py: input/output error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
