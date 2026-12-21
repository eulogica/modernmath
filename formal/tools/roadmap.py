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
    its layer as prose; an example is a section if a statement uses it, and otherwise a
    worked example;
  * a statement that Mathlib or Tau Ceti already formalises (formal/links/, match same,
    general or definition, with consistent pinned declaration evidence) is not a target:
    it is cited by its declaration, where it is needed, and listed in ## Exact supplier
    contracts; an external roadmap requirement is explicitly marked unresolved until
    that roadmap is included or a covering declaration contract is verified;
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
                                             [--report JSON]

Without --strict, --with-dependencies retains its same-sub-area scope and unresolved
external roadmaps are reported without failing a valid partial export. --strict checks
the transitive source graph across all sub-areas and rejects unresolved needs; combined
with --with-dependencies it exports the global closure, grouped by MSC2020 sub-area.
Exit statuses: 0 for successful validation in the selected mode, 1 for validation
problems (written drafts are kept), 2 for usage or input/output errors.
"""
import argparse
import json
import re
import shutil
import sys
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
    "03Cxx": "math.LO", "03Dxx": "math.LO", "03Exx": "math.LO", "03Fxx": "math.LO",
    "06Fxx": "math.RA",
    "12Dxx": "math.AC", "12Jxx": "math.AC",
    "16Dxx": "math.RA", "16Exx": "math.RA", "16Kxx": "math.RA", "16Nxx": "math.RA",
    "16Pxx": "math.RA", "16Sxx": "math.RA", "16Uxx": "math.RA", "16Wxx": "math.RA",
    "16Yxx": "math.RA",
    "18Axx": "math.CT", "18Cxx": "math.CT", "18Exx": "math.CT", "18Fxx": "math.CT",
    "20Bxx": "math.GR", "20Exx": "math.GR", "20Fxx": "math.GR", "20Kxx": "math.GR",
    "22Axx": "math.GR", "22Bxx": "math.GR", "22Dxx": "math.GR", "22Fxx": "math.GR",
    "30Fxx": "math.CV",
    "37Axx": "math.DS", "37Bxx": "math.DS", "37Cxx": "math.DS",
    "46Axx": "math.FA", "46Bxx": "math.FA", "46Cxx": "math.FA", "46Gxx": "math.FA",
    "46Hxx": "math.FA", "46Lxx": "math.OA",
    "54Exx": "math.GN", "54Hxx": "math.GN",
}
# Every area of ModernMath is a core area of Tau Ceti (algebra, analysis, topology, logic,
# ...), so every roadmap says core = true.

SUPPLIERS = {"mathlib": "Mathlib", "tauceti": "Tau Ceti"}
SUPPLIED = ("same", "general", "definition")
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
    left out; the formalisation note that ends an entry is cut off."""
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
        if line.startswith("% formalisation-note"):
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
        A partial/related link, or an invalid covering link, never removes a target.
        """
        label = self.canon(label)
        if label not in self.statements:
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

    def plan(self, stem):
        if stem not in self._plans:
            self._plans[stem] = Plan(self, stem)
        return self._plans[stem]


# --------------------------------------------------------------------------- planning

class Plan:
    """The layers and sections of one entry's roadmap, and where each label goes."""

    def __init__(self, lib, stem):
        self.lib, self.stem, self.name = lib, stem, lib.name[stem]
        self.title, self.opening, items = read_myst(stem)
        self.notes = []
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
        self.layers = self.order(groups)
        firsts = [lab.split(":", 1)[-1].split("-")[0] for lab in mine]
        top = max(set(firsts), key=firsts.count) if firsts else None
        self.prefix = top if top and len(top) <= 4 and firsts.count(top) * 2 >= len(firsts) else None
        self.where = {}      # label -> "§k.i" (targets), "Layer k" (others)
        self.heads = {}      # "§k.i" -> the heading of the section (MyST)
        for k, g in enumerate(self.layers, 1):
            g["n"] = k
            if g["label"]:
                self.where[g["label"]] = f"Layer {k}"
            i = 0
            for it in g["items"]:
                lab = it["label"]
                if it["role"] == "target":
                    i += 1
                    it["id"] = f"{k}.{i}"
                    self.heads[f"§{k}.{i}"] = heading(it, self.prefix)
                    if lab:
                        self.where[lab] = f"§{k}.{i}"
                elif lab and it["role"] != "example":
                    self.where.setdefault(lab, f"Layer {k}")
        self.built = {f"Layer {g['n']}" for g in self.layers
                      if any(it["role"] == "target" for it in g["items"])}
        for n, it in enumerate(self.examples, 1):
            it["n"] = n
            self.where[it["label"]] = f"worked example {n}"

    def order(self, groups):
        """The layers in build order: a stable topological order of the subsections by the
        needs of their targets, which keeps the order of the entry where it is one."""
        own = {}
        for n, g in enumerate(groups):
            for it in g["items"]:
                if it["label"]:
                    own[it["label"]] = n
        after = {n: set() for n in range(len(groups))}
        for n, g in enumerate(groups):
            for it in g["items"]:
                if it["label"] and it["role"] in ("target", "supplied"):
                    for u in self.lib.needs(it["label"]):
                        m = own.get(u)
                        if m is not None and m != n:
                            after[n].add(m)
        done, out = set(), []
        while len(out) < len(groups):
            ready = [n for n in range(len(groups)) if n not in done and after[n] <= done]
            if not ready:
                rest = [groups[n]["title"] for n in range(len(groups)) if n not in done]
                self.notes.append(f"{self.stem}: the subsections {', '.join(rest)} need each "
                                  "other; they are kept in the order of the entry, so a layer "
                                  "cites a later one")
                ready = [min(n for n in range(len(groups)) if n not in done)]
            n = ready[0]
            done.add(n)
            out.append(n)
        if out != sorted(out):
            self.notes.append(f"{self.stem}: the layers are not in the order of the subsections "
                              "(a subsection needs a later one): "
                              + ", ".join(groups[n]["title"] for n in out))
        return [groups[n] for n in out]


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
        name = self.lib.name[loc[1]]
        return f"{name} {loc[2]}" if loc[2] else name

    def need(self, label, layer=None):
        """Record a need of a section of the given layer, and say where it comes from:
        ("own", id), ("other", name, id), ("lib", library, decls), or None. The prose of
        the section's own layer (a remark, a table) is no need."""
        loc = self.locate(label)
        if loc is None:
            return None
        if loc[0] == "lib":
            self.supplier.setdefault(self.lib.canon(label), loc[1])
            l = loc[1][0]
            return ("lib", SUPPLIERS[l["source"]], l["decls"])
        if loc[0] == "own":
            if loc[1].startswith("Layer") and (loc[1] == f"Layer {layer}"
                                               or loc[1] not in self.plan.built):
                return None
            return loc if loc[1].startswith(("§", "Layer")) else None
        stem, where = loc[1], loc[2]
        if where and where.startswith("Layer") and where not in self.lib.plan(stem).built:
            where = None              # a layer of prose only: the roadmap as a whole
        if stem not in self.exported:
            self.missing.add(stem)
        name = self.lib.name[stem]
        self.other.setdefault(name, set())
        if where:
            self.other[name].add(where)
        return ("other", name, where)

    @staticmethod
    def needs_text(found):
        """The references of a *Needs:* paragraph or a Dependencies block, in the order
        Tau Ceti's tooling reads them: this roadmap's own sections first, then the other
        roadmaps, then Mathlib and Tau Ceti, each run closed by a semicolon."""
        own, others, libs = [], {}, {"Mathlib": [], "Tau Ceti": []}
        for f in found:
            if f is None:
                continue
            if f[0] == "own":
                own.append(f[1])
            elif f[0] == "other":
                others.setdefault(f[1], [])
                if f[2]:
                    others[f[1]].append(f[2])
            else:
                libs[f[1]] += [f"`{d}`" for d in f[2]]
        parts = []
        if own:
            parts.append(", ".join(sorted(dict.fromkeys(own), key=section_key)))
        for name, ids in others.items():
            ids = sorted(dict.fromkeys(ids), key=section_key)
            parts.append(f"{name} " + ", ".join(ids) if ids else name)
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
        md = re.sub(r"\[([^\]]*)\]\(#fig-[^)]+\)", r"\1 (a figure of the ModernMath entry)", md)
        md = re.sub(r"\{cite(:[a-z]+)?\}`([^`]+)`", cite, md)
        md = re.sub(r"\{eq\}`([^`]+)`", eq, md)
        md = re.sub(r"\{numref\}`[^`]+`", "the figure of the ModernMath entry", md)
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
        used = {u for it in targets if it["label"] for u in lib.needs(it["label"])}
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
                needs = [self.need(u, g["n"]) for u in dict.fromkeys(self.lib.needs(it["label"] or ""))]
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
            rows = [f"- {i} {self.text(other.heads[i])}" if i in other.heads else f"- {i}" for i in ids]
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
               f"This roadmap is written from the ModernMath entry [{self.text(plan.title)}]({url}) "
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
                    out.append(f"| §{it['id']} | [{KIND_NAME[it['kind']]} {st.get('num', '')}]({anchor})"
                               + (f", tag {tag}" if tag else "") + " |")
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
        doc += ["", "The ModernMath entry has no Lean statements yet, so no signatures are suggested."]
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
        date.fromisoformat(checked)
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
        elif not ((isinstance(info.get("file"), str) and info["file"]
                   and type(info.get("line")) is int and info["line"] > 0)
                  or (isinstance(info.get("signature"), str) and info["signature"]
                      and isinstance(info.get("lean_kind"), str) and info["lean_kind"])):
            problems.append(f"{decl} has neither a source location nor an extracted Lean signature")
        elif info.get("exported") is False:
            problems.append(f"{decl} is private to its file")
        elif "sorryAx" in info.get("axioms", []) or info.get("lean_kind", info.get("kind")) == "axiom":
            problems.append(f"{decl} is an axiom or depends on sorryAx")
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
        elif label in lib.section_entry:
            deps = [it["label"] for g in plan.layers for it in g["items"]
                    if it["role"] in ("target", "supplied") and it["label"]]
        elif label in lib.subsection:
            deps = [it["label"] for g in plan.layers if g["label"] == label for it in g["items"]
                    if it["role"] in ("target", "supplied") and it["label"]]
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


def check(root, *, strict=False, other_roots=(), supplier_declarations=()):
    """Check one or several export trees as a single graph, including cross-area edges.

    Partial mode permits unresolved external roadmaps. Strict mode rejects them and
    requires evidence for explicit library declarations, as supplied by Library.
    Only these explicit roots are read; stale sibling exports cannot satisfy a need.
    """
    problems, sections, layers, needs, readmes, paths = [], {}, {}, {}, {}, {}
    seen_paths = set()
    for scope in (Path(root), *(Path(p) for p in other_roots)):
        if not scope.is_dir():
            problems.append(f"{scope}: no such roadmap directory")
            continue
        for path in sorted(scope.rglob("README.md")):
            if (path.parent / "metadata.toml").exists():
                continue  # the sub-area index, not an entry roadmap
            if path.resolve() in seen_paths:
                continue
            seen_paths.add(path.resolve())
            name = path.parent.name
            if name in readmes:
                problems.append(f"duplicate roadmap name {name}: {paths[name]} and {path}")
                continue
            paths[name] = path
            readmes[name] = path.read_text(encoding="utf-8")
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

    graph = {(name, sec): set() for name, secs in sections.items() for sec in secs}
    for (name, sec), refs in needs.items():
        for other, ids in refs:
            target = other or name
            if target not in sections:
                if strict:
                    problems.append(f"{name} §{sec}: unresolved external roadmap {target}"
                                    + (" " + ", ".join(ids) if ids else ""))
                continue
            for ref in ids:
                ok = (ref.startswith("§") and ref[1:] in sections[target]) or (
                    re.fullmatch(r"Layer \d+", ref) and ref.split()[1] in layers[target])
                if not ok:
                    problems.append(f"{name} §{sec}: needs {target} {ref}, which does not exist")
            graph[(name, sec)].update(expand(target, ids))
    for cycle in cycles(graph):
        problems.append("a cycle of needs: " + " -> ".join(f"{n} §{s}" for n, s in cycle))
    return list(dict.fromkeys(problems))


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
                other = lib.statements.get(u, {}).get("file")
                if (other and other not in want and lib.subarea.get(other) == code
                        and not lib.supplied(u)):
                    want.add(other)
                    todo.append(other)
    return [s for s in lib.strands[code][1] if s in want]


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
    exported = set(stems)
    groups = {code: [s for s in entries if s in exported]
              for code, (_, entries) in lib.strands.items()
              if any(s in exported for s in entries)}
    names = {code: a.name if code == a.subarea and a.name else default_name(lib.strands[code][0])
             for code in groups}
    for code, name in names.items():
        if code not in TOPIC:
            ap.error(f"{code} has no arXiv topic in TOPIC; add one")
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", name):
            ap.error("--name must be a single directory name using letters, digits and underscores")
    if len(set(names.values())) != len(names):
        ap.error("top-level roadmap names collide; choose a different --name")
    if len({lib.name[s] for s in stems}) != len(stems):
        ap.error("entry roadmap names collide; disambiguate their names before exporting")
    if a.report:
        report_path = a.report.resolve()
        if a.report.is_dir() or any(report_path.is_relative_to((a.out / name).resolve())
                                   for name in names.values()):
            ap.error("--report must be a file outside the exported roadmap directories")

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
    suppliers = {label: links for _, w in written for label, links in w.supplier.items()}
    if analysis:
        suppliers.update(analysis["suppliers"])
    declarations = {(link["source"], decl) for links in suppliers.values()
                    for link in links for decl in link["decls"]}
    problems = check(roots[0], strict=a.strict, other_roots=roots[1:],
                     supplier_declarations=declarations)
    required_missing = sorted(set(analysis["stems"]) - exported) if analysis else sorted(missing)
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
    counts = dict(roadmaps=len(written), subareas=len(groups), sections=n,
                  supplied_occurrences=sum(len(w.supplier) for _, w in written),
                  verified_supplier_labels=len(suppliers), unresolved_entries=len(required_missing),
                  problems=len(problems))
    if analysis:
        counts.update(required_roadmaps=len(analysis["stems"]), source_nodes=len(analysis["graph"]),
                      source_edges=sum(len(v) for v in analysis["graph"].values()))
        print(f"Strict global validation: {len(written)} exported roadmaps; "
              f"{counts['required_roadmaps']} required roadmaps; {len(suppliers)} verified supplier "
              f"labels; {len(required_missing)} unresolved entries; {len(problems)} problems.")
    else:
        print(f"Partial validation: {len(problems)} problems inside the export; "
              f"{len(required_missing)} unresolved external entries. Global completeness is not checked.")
    if a.report:
        report = dict(format=1, mode="strict-global" if a.strict else "partial",
                      valid=not problems, counts=counts, exported=stems,
                      required=analysis["stems"] if analysis else None,
                      unresolved=required_missing, problems=problems, notes=list(dict.fromkeys(notes)),
                      suppliers={label: [dict(source=l["source"], match=l["match"], decls=l["decls"],
                                               checked=l["checked"], commit=lib.sources[l["source"]]["commit"])
                                         for l in links] for label, links in sorted(suppliers.items())})
        a.report.parent.mkdir(parents=True, exist_ok=True)
        a.report.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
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
    a = ap.parse_args(argv)
    try:
        return run(a, ap)
    except (OSError, ValueError) as exc:
        print(f"roadmap.py: input/output error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
