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
    general or definition) is not a target: it is cited by its declaration, where it is
    needed, and listed in ## Exact supplier contracts;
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
                                             [--name NAME] [--out DIR]
"""
import argparse
import re
import shutil
import sys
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
        self.links = formal.links()
        self.data = formal.data()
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
        return self.alias.get(label, label)

    def supplied(self, label):
        """The links of a statement to Mathlib or Tau Ceti that make it no target."""
        return [l for l in self.links.get(label, [])
                if l["source"] in SUPPLIERS and l["match"] in SUPPLIED]

    def needs(self, label):
        d = self.src["deps"].get(label, {"statement": [], "proof": []})
        return [self.canon(x) for x in d["statement"] + d["proof"] if self.canon(x) != label]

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
                out += [f"### From {SUPPLIERS[source]}", ""] + rows + [""]
        for name in sorted(self.other):
            stem = next(s for s in lib.subarea if lib.name[s] == name)
            other = lib.plan(stem)
            ids = sorted(self.other[name], key=section_key)
            rows = [f"- {i} {self.text(other.heads[i])}" if i in other.heads else f"- {i}" for i in ids]
            out += [f"### From {name}", ""] + (rows or [f"- the roadmap as a whole"]) + [""]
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
        if not part or part.startswith(("Mathlib", "Tau Ceti")):
            continue
        if part.startswith(("§", "Layer")):
            out.append((None, [x.strip() for x in part.split(", ")]))
        else:
            name, _, rest = part.partition(" ")
            out.append((name, [x.strip() for x in rest.split(", ")] if rest else []))
    return out


def check(root):
    """Check the roadmaps under root as TauCetiRoadmap's README asks ("Writing a roadmap"):
    the order of the parts of each README, that every reference of a *Needs:* paragraph
    names a section, layer or roadmap that exists, that the sections do not need each other
    in a cycle, and timeless wording. Returns the problems found."""
    problems, sections, needs = [], {}, {}
    readmes = {d.name: (d / "README.md").read_text(encoding="utf-8")
               for d in sorted(root.iterdir()) if (d / "README.md").exists()}
    for name, text in readmes.items():
        sections[name] = re.findall(r"^### (\d+\.\d+) ", text, re.M)
        at = [text.find("\n" + h) if i else text.find(h) for i, h in enumerate(ORDER)]
        if any(a < 0 for a in at) or at != sorted(at):
            problems.append(f"{name}: the parts of the README are not {', '.join(ORDER)}, in order")
        for m in TIMELESS.finditer(text):
            line = text[:m.start()].count("\n") + 1
            problems.append(f"{name}/README.md:{line}: wording that is not timeless: {m.group(0)!r}")
        cur = None
        for line in text.split("\n"):
            h = re.match(r"^### (\d+\.\d+) ", line)
            if h:
                cur = h.group(1)
            if line.startswith("*Needs:*") and cur:
                needs[(name, cur)] = parse_needs(line[len("*Needs:*"):].strip())

    def expand(name, ids):
        own = sections.get(name, [])
        if not ids:
            return [(name, s) for s in own]
        out = []
        for i in ids:
            if i.startswith("§"):
                out.append((name, i[1:]))
            elif i.startswith("Layer "):
                out += [(name, s) for s in own if s.split(".")[0] == i.split()[1]]
        return out

    graph = {}
    for (name, sec), refs in needs.items():
        graph[(name, sec)] = []
        for other, ids in refs:
            target = other or name
            if target not in sections:
                continue      # a roadmap outside this export: the export reports it
            for t in ids:
                ok = (t.startswith("§") and t[1:] in sections[target]) or (
                    t.startswith("Layer ") and any(s.split(".")[0] == t.split()[1]
                                                   for s in sections[target]))
                if not ok:
                    problems.append(f"{name} §{sec}: needs {target} {t}, which does not exist")
            graph[(name, sec)] += expand(target, ids)
    # Cycles, by an iterative depth-first search.
    state = {}
    for start in graph:
        if state.get(start):
            continue
        stack = [(start, iter(graph.get(start, [])))]
        state[start] = 1
        path = [start]
        while stack:
            node, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                state[node] = 2
                stack.pop()
                path.pop()
            elif state.get(nxt) == 1:
                cyc = path[path.index(nxt):] + [nxt]
                problems.append("a cycle of needs: " + " -> ".join(f"{n} §{s}" for n, s in cyc))
                state[nxt] = 2
            elif not state.get(nxt):
                state[nxt] = 1
                path.append(nxt)
                stack.append((nxt, iter(graph.get(nxt, []))))
    return problems


# --------------------------------------------------------------------------- the sub-area

def export(lib, code, stems, name, out):
    title = lib.strands[code][0]
    root = out / name
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)
    exported = set(stems)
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


def closure(lib, stems, code):
    """The entries of the strand that the given ones need, with them, in document order."""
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


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("subarea", nargs="?", help="a sub-area of MSC2020 that holds entries, such as 03Exx")
    ap.add_argument("--list", action="store_true", help="list the sub-areas and their entries")
    ap.add_argument("--entries", nargs="+", metavar="STEM",
                    help="export only these entries of the sub-area (stems, or their names without numbers)")
    ap.add_argument("--with-dependencies", action="store_true",
                    help="with --entries, add the entries of the sub-area that they need")
    ap.add_argument("--name", help="the directory of the top-level roadmap (by default from the sub-area's title)")
    ap.add_argument("--out", type=Path, default=OUT, help=f"where to write (default {OUT.relative_to(ROOT)})")
    a = ap.parse_args(argv)
    lib = Library()
    if a.list:
        for code, (title, stems) in lib.strands.items():
            print(f"{code}  {TOPIC.get(code, '?'):8} {title} ({len(stems)} entries)")
        return 0
    if a.subarea not in lib.strands:
        ap.error(f"{a.subarea!r} holds no entries; see --list")
    if a.subarea not in TOPIC:
        sys.exit(f"{a.subarea} has no arXiv topic in TOPIC; add one")
    stems = lib.strands[a.subarea][1]
    if a.entries:
        by_slug = {layout.unnumbered(s.split("/")[1]): s for s in stems}
        chosen = []
        for e in a.entries:
            s = e if e in stems else by_slug.get(layout.unnumbered(e.split("/")[-1]))
            if s is None:
                ap.error(f"{e} is not an entry of {a.subarea}")
            chosen.append(s)
        stems = closure(lib, chosen, a.subarea) if a.with_dependencies else [s for s in stems if s in chosen]
    name = a.name or default_name(lib.strands[a.subarea][0])
    notes, missing, written = export(lib, a.subarea, stems, name, a.out)
    root = a.out / name
    n = sum(1 for p, _ in written for g in p.layers for it in g["items"] if it["role"] == "target")
    sup = sum(len(w.supplier) for _, w in written)
    print(f"Wrote {root}: {len(written)} roadmaps, {n} sections, {sup} supplied statements.")
    for note in notes:
        print("  note: " + note)
    for problem in check(root):
        print("  problem: " + problem)
    for stem, users in missing.items():
        print(f"  needs {lib.name[stem]} ({stem}), not in this export, from: {', '.join(sorted(set(users)))}")
    if missing:
        print("  Export those entries too (--with-dependencies adds those of this sub-area), "
              "or cite the Tau Ceti roadmaps that build them.")
    print("Read every file before proposing it (LEAN-PLAN.md, \"Proposing a roadmap\"): check it against "
          "Tau Ceti's guidance, and cite the existing roadmaps of Tau Ceti that cover the same ground.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
