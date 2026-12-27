#!/usr/bin/env python3
"""The Mathematics Subject Classification (MSC2020) as the tree of ModernMath.

ModernMath is organised as a tree whose root, of rank 0, is its home page. The
nodes of ranks 1, 2 and 3 are the classes of MSC2020:

  * rank 1, an *area*: a two-digit class such as ``46-XX`` Functional analysis;
  * rank 2, a *sub-area*: a three-character class such as ``46Bxx``;
  * rank 3, a *subject*: a five-character class such as ``46B20``.

The nodes of rank 4 are the pages of ModernMath ("entries" in the code), each under the subject of its
primary MSC2020 code, as msc/entries.tsv gives it; their other codes are edges of
the cross-reference graph (type "secondary code").

The hyphen classes (``46-01`` Introductory exposition, ...) say what kind of work
something is, not what it is about, so they are kept in the database as *forms* but
are not nodes of the tree.

MSC2020 also points from one class to others: "[See also 46G10]", "[See mainly
22Fxx]" and "{For operator ergodic theory, see mainly 47A35}". These pointers are
the edges of a second graph, the *cross-reference graph*: the tree with these edges
added.

Everything is read from msc/MSC_2020.csv, the official file of msc2020.org, kept
byte for byte (its SHA-256 is checked), with the letters that its Latin-1 encoding
lost restored from msc/encoding-fixes.tsv.

Usage (standard library only):

  python3 msc/tools/msc.py check            # check the data and msc/entries.tsv; print the counts
  python3 msc/tools/msc.py build [OUTDIR]   # write msc.sqlite, msc-tree.json and
                                            # msc-crossref.json (default msc/_build)
"""

import csv
import hashlib
import json
import re
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
CSV = HERE / "MSC_2020.csv"
FIXES = HERE / "encoding-fixes.tsv"
ENTRIES = HERE / "entries.tsv"
LATEX_TOOLS = HERE.parent / "latex" / "tools"
SHA256 = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
SOURCE = "https://msc2020.org/MSC_2020.csv"
LICENCE = ("MSC2020, (c) 2020 Mathematical Reviews and zbMATH, "
           "CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/)")

ROOT = "ModernMath"
ROOT_TITLE = "ModernMath"

AREA = re.compile(r"\d\d-XX")
SUBAREA = re.compile(r"\d\d[A-Z]xx")
SUBJECT = re.compile(r"\d\d[A-Z]\d\d")
FORM = re.compile(r"\d\d-\d\d")
CODE = re.compile(r"(?<![\w-])\d\d(?:-XX|[A-Z]xx|[A-Z]\d\d|-\d\d)(?![\w-])")

KINDS = {1: "area", 2: "sub-area", 3: "subject", 4: "entry"}
TYPES = ("see also", "see mainly", "for ... see")
SECONDARY = "secondary code"  # an edge from an entry to one of its other subjects


def rank_of(code):
    for rank, pattern in ((1, AREA), (2, SUBAREA), (3, SUBJECT)):
        if pattern.fullmatch(code):
            return rank
    return None


def parent_of(code):
    rank = rank_of(code)
    if rank == 1:
        return ROOT
    if rank == 2:
        return code[:2] + "-XX"
    if rank == 3:
        return code[:3] + "xx"
    return code[:2] + "-XX"  # a form belongs to its area, outside the tree


# --------------------------------------------------------------------------- reading


def read_fixes():
    fixes = {}
    with FIXES.open(encoding="utf-8", newline="") as f:
        lines = [line for line in f if not line.startswith("#")]
    for row in csv.DictReader(lines, delimiter="\t"):
        fixes[row["code"], row["field"]] = (row["official"], row["restored"])
    return fixes


def read():
    """The classes of MSC2020: {code: {"text", "description"}}, in the file's order."""
    data = CSV.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != SHA256:
        raise SystemExit(f"{CSV.name}: SHA-256 {digest}, expected {SHA256}; "
                         "the official file has changed: see msc/README.md")
    lines = data.decode("latin-1").split("\r\n")
    if lines[0] != "code\ttext\tdescription":
        raise SystemExit(f"{CSV.name}: unexpected header {lines[0]!r}")
    fixes = read_fixes()
    used = set()
    classes = {}
    for n, line in enumerate(lines[1:], 2):
        if not line:
            continue
        fields = line.split("\t")
        if len(fields) != 3 or not all(len(x) >= 2 and x[0] == x[-1] == '"' for x in fields):
            raise SystemExit(f"{CSV.name}:{n}: cannot read {line[:60]!r}")
        code, text, description = (x[1:-1] for x in fields)
        record = {"text": text, "description": description}
        for field in ("text", "description"):
            if (code, field) in fixes:
                official, restored = fixes[code, field]
                if record[field] != official:
                    raise SystemExit(f"{FIXES.name}: {code} {field} is not {official!r} in {CSV.name}")
                record[field] = restored
                used.add((code, field))
            elif "?" in record[field] and re.search(r"(?:^|[\w'])\?\w", record[field]):
                raise SystemExit(f"{CSV.name}:{n}: {code} {field} has a lost letter: {record[field]!r}; "
                                 f"add it to {FIXES.name}")
        if code in classes:
            raise SystemExit(f"{CSV.name}:{n}: {code} appears twice")
        classes[code] = record
    unused = set(fixes) - used
    if unused:
        raise SystemExit(f"{FIXES.name}: not used: {sorted(unused)}")
    return classes


MATHS = re.compile(r"(\\\(.*?\\\))")
QUOTED = re.compile(r"``(.*?)''")


def typographic(text):
    """The text with TeX's quotation marks and en dashes as typographic ones, since the
    places that show it do not run TeX on it: "``smooth'' functions" is “smooth”
    functions. Its maths, \\(...\\), stays as it is."""
    text = QUOTED.sub("“\\1”", text)
    return "".join(part if i % 2 else part.replace("--", "–")
                   for i, part in enumerate(MATHS.split(text)))


def title(code, record):
    """The title of a class, for the reader (typographic): its text, but for "99" classes
    the line that MSC prints."""
    if code.endswith("99") and record["description"].startswith("None of the above"):
        return typographic(record["description"])
    return typographic(record["text"])


# --------------------------------------------------------------------- cross-references

NOTE = re.compile(r"\\\{(.*?)(?:\\\}|$)|\[([^\]]*)\]")
FOR = re.compile(r"^\s*for\s+(.*?),?\s+see\b", re.I)


def notes(code, record):
    """The notes of a class: the text in "\\{...\\}" and "[...]" after its text."""
    description = record["description"]
    if not description.startswith(record["text"]) and not code.endswith("99"):
        raise SystemExit(f"{code}: description does not start with the text")
    rest = description[len(record["text"]):] if description.startswith(record["text"]) else ""
    return [m.group(1) if m.group(1) is not None else m.group(2) for m in NOTE.finditer(rest)]


def cross_references(code, record):
    """The cross-references of a class, as dicts: target, type, scope, qualifier, note.

    "[See also X]" and "[See mainly X]" give edges of type "see also" and "see
    mainly"; in "[See mainly X, and also Y]" the codes after "and also" are "see
    also". "{For A, see X; for B, see also Y}" gives edges of type "for ... see"
    with the scope "A" or "B", and the qualifier "also", "mainly" or "especially"
    when the note has one. Codes after "especially" or "in particular" keep the type
    of their clause, with that qualifier.
    """
    out = []
    for note in notes(code, record):
        for clause in (c.strip() for c in note.split(";")):
            if not clause:
                continue
            low = clause.lower()
            scope = None
            m = FOR.match(clause)
            if m:
                kind, scope = "for ... see", m.group(1).strip()
                body = clause[m.end():]
            elif low.startswith(("see mainly", "siehe hauptsächlich")):
                kind, body = "see mainly", clause[len("see mainly"):]
            elif low.startswith(("see also", "siehe auch")):
                kind, body = "see also", clause[len("see also"):]
            elif low.startswith("see"):
                kind, body = "see also", clause[len("see"):]
            else:
                continue
            qualifier = None
            if kind == "for ... see":
                head = body.strip().lower()
                for q in ("also", "mainly", "especially"):
                    if head.startswith(q):
                        qualifier = q
            current_kind = kind
            pos = 0
            for c in CODE.finditer(body):
                between = body[pos:c.start()].lower()
                pos = c.end()
                if "and also" in between or ("also" in between and current_kind == "see mainly"):
                    current_kind, qualifier = ("see also", None) if kind != "for ... see" else (kind, "also")
                elif "especially" in between:
                    qualifier = "especially"
                elif "in particular" in between:
                    qualifier = "in particular"
                elif "through" in between:
                    qualifier = "through"
                out.append({"target": c.group(), "type": current_kind, "scope": scope,
                            "qualifier": qualifier, "note": clause})
    return out


# ------------------------------------------------------------------------- entries


def read_entries(classes):
    """The entries of ModernMath with their codes, in document order, checked against
    the LaTeX sources (every entry exactly once) and against MSC2020 (subjects only)."""
    sys.path.insert(0, str(LATEX_TOOLS))
    import layout
    import site_map
    stems = [s for s in layout.stems() if not layout.is_intro(s)]
    label = layout.page_labels() if all(s in layout.primary_codes() for s in stems) else {}
    with ENTRIES.open(encoding="utf-8", newline="") as f:
        lines = [line for line in f if not line.startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    problems = []
    seen = set()
    out = []
    for n, row in enumerate(rows, 2):
        stem = (row.get("stem") or "").strip()
        primary = (row.get("primary") or "").strip()
        secondary = (row.get("secondary") or "").split()
        if stem in seen:
            problems.append(f"{stem} has two lines")
        seen.add(stem)
        if stem not in stems:
            problems.append(f"{stem} is not a page of ModernMath (latex/modernmath.tex)")
            continue
        for code in [primary] + secondary:
            if not SUBJECT.fullmatch(code) or code not in classes:
                problems.append(f"{stem}: {code!r} is not a five-character subject of MSC2020")
        if primary in secondary:
            problems.append(f"{stem}: {primary} is both primary and secondary")
        text = (LATEX_TOOLS.parents[1] / "latex" / "entries" / f"{stem}.tex").read_text(encoding="utf-8")
        m = re.search(r"\\section\{(.*?)\}\\label", text)
        out.append({"stem": stem, "label": label.get(stem, ""), "title": site_map.plain(m.group(1)) if m else stem,
                    "url": f"/{site_map.myst_slug(stem)}", "part": layout.PART_TITLE[layout.part_of(stem)],
                    "primary": primary, "secondary": secondary, "note": (row.get("note") or "").strip()})
    missing = [s for s in stems if s not in seen]
    if missing:
        problems.append("pages with no line, add them with their MSC2020 codes: " + ", ".join(missing))
    problems += placement(layout, classes, {e["stem"]: e["primary"] for e in out})
    if problems:
        raise SystemExit(f"{ENTRIES.name}:\n  " + "\n  ".join(problems))
    order = {s: i for i, s in enumerate(stems)}
    return sorted(out, key=lambda e: order[e["stem"]])


def placement(layout, classes, primary):
    """Where the entries are: each in the area of its primary code (the folder of the area,
    whose title is that of MSC2020), in the strand of its sub-area, and the sub-areas of an
    area in the order of MSC2020 (latex/entries/<area>/part.tex)."""
    problems = []
    for folder, title, _ in layout.PARTS:
        area = f"{folder[:2]}-XX"
        # The title in the list of the areas is plain text: K-theory for \(K\)-theory.
        if area not in classes or MATHS.sub(lambda m: m.group(1)[2:-2], classes[area]["text"]) != title:
            problems.append(f"latex/tools/layout.py: {folder} should be named after an area of "
                            f"MSC2020, as {area} {classes.get(area, {}).get('text', '?')!r}")
    starts = dict(layout.strands())
    strand, part, last = None, None, ""
    for stem in layout.stems():
        if layout.is_intro(stem):
            strand, part, last = None, layout.part_of(stem), ""
            continue
        strand = starts.get(stem, strand)
        code = primary.get(stem)
        if not code:
            continue
        sub = f"{code[:3]}xx"
        if part[:2] != code[:2]:
            problems.append(f"{stem}: its primary code {code} is in the area {code[:2]}-XX; move it "
                            f"to the folder of that area")
        elif not strand or not strand.startswith(sub + " "):
            problems.append(f"{stem}: its primary code {code} is in the sub-area {sub}; put it in "
                            f"the strand of {sub} in {part}/part.tex")
        elif sub < last:
            problems.append(f"{stem}: the sub-areas of {part} should come in the order of MSC2020 "
                            f"({sub} after {last})")
        last = max(last, sub)
    return problems


# ---------------------------------------------------------------------- the database


def database(classes, entries=()):
    """Nodes, tree edges and cross-reference edges; with entries (read_entries), the
    tree goes down to rank 4 and the entries' secondary codes are cross-references."""
    nodes = [{"id": ROOT, "rank": 0, "kind": "root", "title": ROOT_TITLE, "text": None,
              "description": None, "parent": None}]
    tree = []
    forms = []
    for code, record in classes.items():
        rank = rank_of(code)
        node = {"id": code, "rank": rank, "kind": KINDS.get(rank, "form"), "title": title(code, record),
                "text": record["text"], "description": record["description"], "parent": parent_of(code)}
        if rank is None:
            if not FORM.fullmatch(code):
                raise SystemExit(f"{code}: not an MSC2020 code")
            forms.append(node)
        else:
            nodes.append(node)
            tree.append({"parent": node["parent"], "child": code})
    known = {n["id"] for n in nodes} | {n["id"] for n in forms}
    for edge in tree:
        if edge["parent"] not in known:
            raise SystemExit(f"{edge['child']}: its parent {edge['parent']} is not in MSC2020")
    crossref = []
    missing = []
    for code, record in classes.items():
        for x in cross_references(code, record):
            if x["target"] not in known:
                missing.append((code, x["target"]))
                continue
            crossref.append({"source": code, **x})
    for e in entries:
        nodes.append({"id": e["stem"], "rank": 4, "kind": "entry", "title": e["title"], "text": None,
                      "description": e["note"] or None, "parent": e["primary"], "url": e["url"],
                      "part": e["part"]})
        tree.append({"parent": e["primary"], "child": e["stem"]})
        for code in e["secondary"]:
            crossref.append({"source": e["stem"], "target": code, "type": SECONDARY, "scope": None,
                             "qualifier": None, "note": "secondary MSC2020 code of the entry"})
    return nodes, forms, tree, crossref, missing


def nested(nodes):
    children = {}
    for n in nodes[1:]:
        children.setdefault(n["parent"], []).append(n)

    def build(n):
        out = {"id": n["id"], "rank": n["rank"], "title": n["title"]}
        if n.get("url"):
            out["url"] = n["url"]
        kids = children.get(n["id"], [])
        if kids:
            out["children"] = [build(k) for k in kids]
        return out

    return build(nodes[0])


SCHEMA = """
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE node (
  id TEXT PRIMARY KEY,          -- 'ModernMath', an MSC2020 code, or an entry's stem
  rank INTEGER,                 -- 0 root, 1 area, 2 sub-area, 3 subject, 4 entry; NULL for a form
  kind TEXT NOT NULL,           -- root, area, sub-area, subject, entry, form
  title TEXT NOT NULL,          -- as MSC2020 prints it
  text TEXT, description TEXT,  -- the two columns of the official file
  parent TEXT REFERENCES node(id),
  in_tree INTEGER NOT NULL,     -- 0 for the forms (hyphen classes)
  url TEXT,                     -- an entry's page on modernmath.com
  part TEXT                     -- an entry's part
);
CREATE TABLE tree_edge (parent TEXT NOT NULL REFERENCES node(id), child TEXT NOT NULL REFERENCES node(id));
CREATE TABLE crossref_edge (
  source TEXT NOT NULL REFERENCES node(id),
  target TEXT NOT NULL REFERENCES node(id),
  type TEXT NOT NULL,           -- 'see also', 'see mainly', 'for ... see', 'secondary code'
  scope TEXT,                   -- for 'for ... see': the topic A of "For A, see ..."
  qualifier TEXT,               -- also, mainly, especially, in particular, through
  note TEXT NOT NULL            -- the clause of MSC2020 that gives the edge
);
-- The tree: ranks 0 to 4.
CREATE VIEW tree_graph AS SELECT parent AS source, child AS target, 'tree' AS type FROM tree_edge;
-- The cross-reference graph: the tree with the cross-references added.
CREATE VIEW crossref_graph AS
  SELECT source, target, type FROM tree_graph
  UNION ALL SELECT source, target, type FROM crossref_edge;
CREATE INDEX node_parent ON node(parent);
CREATE INDEX crossref_source ON crossref_edge(source);
CREATE INDEX crossref_target ON crossref_edge(target);
"""


def write(outdir, nodes, forms, tree, crossref):
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / "msc.sqlite"
    if path.exists():
        path.unlink()
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    db.executemany("INSERT INTO meta VALUES (?, ?)", [
        ("source", SOURCE), ("sha256", SHA256), ("licence", LICENCE),
        ("fixes", "msc/encoding-fixes.tsv")])
    db.executemany("INSERT INTO node VALUES (:id, :rank, :kind, :title, :text, :description, :parent, :in_tree, "
                   ":url, :part)",
                   [{"url": None, "part": None, **n, "in_tree": 1} for n in nodes]
                   + [{"url": None, "part": None, **n, "in_tree": 0} for n in forms])
    db.executemany("INSERT INTO tree_edge VALUES (:parent, :child)", tree)
    db.executemany("INSERT INTO crossref_edge VALUES (:source, :target, :type, :scope, :qualifier, :note)", crossref)
    db.commit()
    db.close()
    meta = {"source": SOURCE, "sha256": SHA256, "licence": LICENCE}
    (outdir / "msc-tree.json").write_text(json.dumps({"meta": meta, "tree": nested(nodes)},
                                                     ensure_ascii=False, separators=(",", ":")),
                                          encoding="utf-8", newline="\n")
    used_forms = {e["target"] for e in crossref} | {e["source"] for e in crossref}
    graph_nodes = [{k: n[k] for k in ("id", "rank", "kind", "title", "url") if n.get(k) is not None}
                   for n in nodes + [f for f in forms if f["id"] in used_forms]]
    edges = ([{"source": e["parent"], "target": e["child"], "type": "tree"} for e in tree]
             + [{k: v for k, v in e.items() if v is not None} for e in crossref])
    (outdir / "msc-crossref.json").write_text(json.dumps({"meta": meta, "nodes": graph_nodes, "edges": edges},
                                                         ensure_ascii=False, separators=(",", ":")),
                                              encoding="utf-8", newline="\n")
    return path


def summary(nodes, forms, tree, crossref, missing):
    by_rank = {r: sum(1 for n in nodes if n["rank"] == r) for r in range(5)}
    by_type = {t: sum(1 for e in crossref if e["type"] == t) for t in TYPES + (SECONDARY,)}
    lines = [f"tree: 1 root, {by_rank[1]} areas, {by_rank[2]} sub-areas, {by_rank[3]} subjects, "
             f"{by_rank[4]} pages ({len(tree)} edges); {len(forms)} forms outside the tree",
             "cross-references: " + ", ".join(f"{n} {t}" for t, n in by_type.items())
             + f" ({len(crossref)} edges)"]
    if missing:
        lines.append(f"cross-references to codes that are not in MSC2020 ({len(missing)}): "
                     + ", ".join(f"{s} -> {t}" for s, t in missing))
    return "\n".join(lines)


def main(argv):
    if len(argv) < 2 or argv[1] not in ("check", "build"):
        print(__doc__)
        return 2
    classes = read()
    nodes, forms, tree, crossref, missing = database(classes, read_entries(classes))
    expected = (63, 534, 5503, 503)
    got = (sum(n["rank"] == 1 for n in nodes), sum(n["rank"] == 2 for n in nodes),
           sum(n["rank"] == 3 for n in nodes), len(forms))
    if got != expected:
        raise SystemExit(f"counts {got}, expected {expected} (areas, sub-areas, subjects, forms)")
    print(summary(nodes, forms, tree, crossref, missing))
    if argv[1] == "build":
        path = write(argv[2] if len(argv) > 2 else HERE / "_build", nodes, forms, tree, crossref)
        print(f"wrote {path} and the JSON files next to it")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
