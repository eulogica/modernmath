#!/usr/bin/env python3
"""Number the MyST statements as in the LaTeX version, link each statement to what
it rests on and what uses it, and draw the map of the encyclopaedia on the front page.

Run by the build workflow, before `myst build`, on the checked-out working copy
(the workflow restores the files afterwards). The files in the repository never
contain what it adds, so authors do not maintain it. Running it twice does
nothing the second time.

  * Every statement whose label has a LaTeX twin gets that twin's number, as
    `:enumerator: 5.2`, so that both versions number it alike and a reference
    from another page reads "Proposition 3.2" rather than "Proposition 1".
    Proofs are left unnumbered, as in the LaTeX version.
  * Every proof gets a label, proof-<label of the statement it proves>, taken
    from its LaTeX twin (the proofs of an entry come in the same order in both
    versions).
  * After every statement comes a short block of links, from the \\uses lists of
    the LaTeX sources: what the statement and its proof use, what uses it, its tag
    and its proof tree.
  * Every figure gets its LaTeX twin's number, and the statements its proof
    illustrates (\\illustrates in the LaTeX source) name it in their links. A
    figure fig-NAME is followed by its interactive version, widgets/NAME.mjs,
    when there is one.
  * Every proof is shown under its statement, folded (`:class: dropdown`), so that
    the statements can be scanned. A proof that the sources give elsewhere (the
    proof of a reproduced preprint's main result, after the lemmas it uses, or a
    proof that one Proofs entry gives of another's statement) is moved under its
    statement, and a short note stays where it was (relocate()). A proof on a page
    for readers also shows, inside it, the statements of the Proofs entries that it
    uses, each with its proofs, so that the full argument is on the page of the
    statement (latex/tools/site_map.py, cited_from_proofs()). Each Proofs entry
    opens with its roadmap (widgets/entry-roadmap.mjs).
  * The line "% areas-of-modernmath" in index.md becomes the list of the areas of
    MSC2020, the children of the root of the tree of ModernMath (msc/tools/pages.py).
  * The table of contents in myst.yml lists each area's entries by pattern; the
    sidebar groups them by sub-area of MSC2020, as the strands of the area's
    part.tex do.
  * Under the title of every entry comes its place in the tree of ModernMath: the
    path from the root to the subject of its primary MSC2020 code, its secondary
    codes, and a link to it in the interactive tree (msc/tools/pages.py).
  * The line "% map-of-the-encyclopaedia" in index.md becomes the map, drawn by
    widgets/encyclopaedia-map.mjs from data that latex/tools/site_map.py reads
    from the LaTeX sources, and the line "% search-of-modernmath" the search box of
    widgets/search-box.mjs, which loads the search of every view (/search/search.js,
    latex/tools/search.py).
  * mystmd shows page titles (in the heading, the sidebar, the breadcrumbs, the
    links to other pages and the browser tab) and the titles in its
    bibliographies as plain text, so maths there would appear as raw TeX. Each
    page title gets its maths in Unicode ("S∞"), and the build reads a copy of
    references.bib with the same change, kept in the temporary folder: the LaTeX
    version uses references.bib as it is.

It fails (and the build with it) if a MyST statement has no LaTeX twin or the
proofs of an entry do not follow the LaTeX order.

Usage: python3 tools/site_map.py        (from the myst/ folder or anywhere)
"""
import json
import re
import sys
import tempfile
from pathlib import Path

MYST = Path(__file__).resolve().parent.parent
ROOT = MYST.parent
sys.path.insert(0, str(ROOT / "latex" / "tools"))
import site_map  # noqa: E402  (latex/tools/site_map.py)
import layout  # noqa: E402  (latex/tools/layout.py)
sys.path.insert(0, str(ROOT / "formal" / "tools"))
import formal  # noqa: E402  (formal/tools/formal.py)
import status as result_status  # noqa: E402  (latex/tools/status.py)
import depgraph  # noqa: E402  (latex/tools/depgraph.py)
import atlas  # noqa: E402  (latex/tools/atlas.py)

SITE = layout.SITE
FORMAL = formal.Formal()
MARK = "% map-of-the-encyclopaedia"
SEARCH_MARK = "% search-of-modernmath"
EXPLORE_MARK = "% explore-modernmath"
AREAS = "% areas-of-modernmath"

# The cards on the front page that lead to the views of ModernMath, each with its
# artwork (images/modernmath/art; see AGENTS.md): title, address, image, one line.
EXPLORE = [
    ("Search", f"{SITE}/search/", "explore-search.jpg",
     "Statements by title, tag, number or the words of their text; entries, areas "
     "and classes of MSC2020."),
    ("Dependency graphs", f"{SITE}/depgraph/", "explore-dependency-graphs.jpg",
     "For each area: its entries, one entry, or one statement with what it rests on "
     "and what rests on it."),
    ("Proof trees", f"{SITE}/proof-tree/", "explore-proof-trees.jpg",
     "The dependency graph of the whole encyclopaedia, with the main results at the top."),
    ("Atlas", f"{SITE}/atlas/", "explore-atlas.jpg",
     "Every statement on one map: what is formalised at the centre, the rest farther "
     "out the more of what it rests on remains to be formalised."),
    ("LaTeX version and PDF", f"{SITE}/latex/", "explore-latex.jpg",
     "A permanent tag for every definition, theorem and remark, and a PDF of the "
     "whole work."),
    ("Formalisation", f"{SITE}/latex/formalisation.html", "explore-formalisation.jpg",
     "The statements linked to the declarations of Mathlib, the Lean library, that "
     "formalise them."),
]


def explore_cards():
    """The grid of cards for EXPLORE_MARK (mystmd only: the Sphinx check never sees it):
    two to a row on a phone, three on wider screens, so that the six fill two rows."""
    out = ["::::{grid} 2 3 3 3", ":class: mm-explore", ""]
    for title, url, image, line in EXPLORE:
        out += [f":::{{card}} {title}", f":link: {url}",
                f"![](../images/modernmath/art/{image})", "^^^", line, ":::", ""]
    return "\n".join(out + ["::::"])
PLACE = "% place-in-the-tree"
PROOFS_MARK = "% proofs-section"
DONE = "% statement-links"
DIRECTIVE = re.compile(r"^:::\{prf:(\w+)\}(.*)$")
FIGURE = re.compile(r"^:::\{figure\}")
OPTION = re.compile(r"^:(\w+):\s*(.*)$")
ABBR = {"definition": "Def.", "theorem": "Thm.", "proposition": "Prop.", "corollary": "Cor.",
        "lemma": "Lem.", "conjecture": "Conj.", "example": "Ex.", "remark": "Rem."}
LONGEST = 12  # longer lists end with a link to the tag page
BIBLIOGRAPHY = re.compile(r"^(\s*)- \.\./references/([\w-]+)\.bib$", re.M)
PLAIN_BIBLIOGRAPHY = Path(tempfile.gettempdir()) / "modernmath-references"


def myst_label(label):
    return label.replace(":", "-", 1)


class Context:
    def __init__(self, src):
        self.st = {s["label"]: s for s in src["statements"]}
        self.numbers = {l: s["num"] for l, s in self.st.items()}
        self.aliases = src["aliases"]
        self.numbers.update({a: self.numbers[l] for a, l in self.aliases.items()})
        self.deps = src["deps"]
        self.used_by = {}
        for v, d in self.deps.items():
            for u in d["statement"] + d["proof"]:
                if u in self.st and v in self.st and u != v:
                    self.used_by.setdefault(u, set()).add(v)
        # Proofs of each entry, in order, and the label each will carry.
        self.proofs, self.proof_label, seen = {}, {}, {}
        for i, p in enumerate(src["proofs"]):
            t = p["target"]
            seen[t] = seen.get(t, 0) + 1
            lab = "proof-" + myst_label(t) + ("" if seen[t] == 1 else f"-{seen[t]}")
            self.proofs.setdefault(p["file"], []).append((t, lab, p["section"], p["follows"], i))
            self.proof_label.setdefault(t, (lab, p["section"]))
        self.fold = site_map.proof_entries(src)
        # Every proof is shown, folded, under its statement: the proofs that do not
        # come straight after it in the sources are moved there (relocate()), and a
        # proof on a page for readers also shows what it cites from the Proofs entries.
        self.relocated = site_map.relocated(src)
        self.cited = site_map.cited_from_proofs(src)
        self.moved = {}        # statement -> [(proof label, body lines)], filled by relocate()
        self.raw_statement = {}  # statement -> (kind, title, body lines), read by relocate()
        self.raw_proofs = {}   # statement -> [body lines of each proof], read by relocate()
        self.entry_label = {e["n"]: e["label"] for e in src["entries"]}
        self.flag = result_status.classify(src, FORMAL.links)
        self.src = src
        self.figures = {myst_label(f["label"]): f for f in src["figures"] if f["label"]}
        self.illustrated = {}
        for f in src["figures"]:
            for target in f["illustrates"]:
                self.illustrated.setdefault(target, []).append(f)
        self.tags = {}
        for line in (ROOT / "latex" / "tags").read_text().splitlines():
            parts = line.split()
            if len(parts) == 2 and not line.startswith("#"):
                self.tags[parts[1]] = parts[0]

    def ref(self, label):
        s = self.st[label]
        return f"{{prf:ref}}`{ABBR.get(s['kind'], s['kind'])} {s['num']} <{myst_label(label)}>`"

    def listing(self, labels, label):
        keys = sorted((l for l in labels if l in self.st and l != label),
                      key=lambda l: tuple(int(x) for x in self.st[l]["num"].split(".")))
        shown = ", ".join(self.ref(l) for l in keys[:LONGEST])
        if len(keys) > LONGEST and label in self.tags:
            shown += f", [and {len(keys) - LONGEST} more]({SITE}/latex/tag/{self.tags[label]}.html)"
        return shown

    def proved_block(self, stem):
        """For a Proofs entry: a word on the folded proofs, and the roadmap of the entry."""
        if stem not in self.fold:
            return []
        rows = ["Every proof is folded under its statement: click “Proof” to open one."]
        out = [":::{div}", ":class: dep-links proved-here", ""] + "\n\n".join(rows).split("\n") \
            + [":::", ""]
        roadmap = site_map.roadmap(self.src, stem, "myst")
        if roadmap:
            out += [":::{anywidget} ../widgets/entry-roadmap.mjs",
                    json.dumps({"data": roadmap}, ensure_ascii=False), ":::", ""]
        return out

    def cited_block(self, label):
        """A statement of a Proofs entry and its proofs, as copied into a folded proof
        that cites it on a page for readers (the statement keeps its number and links
        to its place in the Proofs entry; equation labels are dropped from the copy,
        so that references still lead to the originals)."""
        if label not in self.raw_statement:
            return []
        kind, title, body = self.raw_statement[label]
        s = self.st[label]
        name = f"{{prf:ref}}`{kind.capitalize()} {s['num']} <{myst_label(label)}>`"
        where = self.entry_label.get(s["section"], "")
        head = f"**{name}**" + (f" ({title})" if title else "")
        if where:
            head += f", in [](#{myst_label(where)})"
        out = [":::{div}", ":class: cited-proof", "", head + ".", ""] + strip_labels(body)
        for proof in self.raw_proofs.get(label, []):
            proof = strip_labels(proof)
            k = next((n for n, line in enumerate(proof) if line.strip()), None)
            if k is not None and re.match(r"[\w(\\{*$]", proof[k].lstrip()) \
                    and not proof[k].lstrip().startswith("$$"):
                proof = proof[:k] + ["*Proof.* " + proof[k].lstrip()] + proof[k + 1:]
            else:
                proof = ["*Proof.*", ""] + proof
            out += [""] + proof
        return out + [":::"]

    def lean_row(self, label):
        """The formalisations of a statement (formal/), as on the LaTeX site."""
        parts = []
        for l in FORMAL.links[label]:
            src = FORMAL.sources[l["source"]]
            native = l["source"] == "modernmath"
            decls = ", ".join(
                f"[`{d}`]({FORMAL.decl_url(l['source'], d)})"
                + (f" ({formal.flags_markdown(FORMAL.flags(l['source'], d)[1:])})" if native else "")
                for d in l["decls"])
            parts.append(f"*{formal.MATCHES[l['match']]}* in {src['name']} "
                         f"({'native' if native else 'imported'}): {decls}")
        row = "**Lean** " + "; ".join(parts)
        if label in self.tags:
            row += f" · [details]({SITE}/latex/tag/{self.tags[label]}.html#formalisation)"
        return row

    def lean_code(self, label):
        """The Lean code of the declarations linked to a statement, folded, each with its
        full statement as Lean prints it and its credit, as on the LaTeX site."""
        parts, names = [], []
        for l in FORMAL.links.get(label, []):
            src = FORMAL.sources[l["source"]]
            for d in l["decls"]:
                info = FORMAL.info(l["source"], d)
                code = formal.code_of(info)
                if not info.get("file") or not code:
                    continue
                names.append(src["name"])
                texts = [code] + ([info["signature"]] if info.get("signature") else [])
                fence = "`" * max([3] + [len(r) + 1 for x in texts for r in re.findall(r"`+", x)])
                flags = formal.flags_markdown(FORMAL.flags(l["source"], d))
                origin = "native" if l["source"] == "modernmath" else "imported"
                flags = flags.replace(src["name"], f"{src['name']}, {origin}", 1)
                parts += ["", f"**`{d}`** ({formal.MATCHES[l['match']]}; {flags})", "", f"{fence}lean"] \
                    + code.split("\n") + [fence]
                if info.get("signature"):
                    parts += ["", "Its full statement, as Lean prints it, with the variables in force:",
                              "", f"{fence}lean"] + info["signature"].split("\n") + [fence]
                owner = "; ".join(x for x in (
                    f"Copyright (c) {info['copyright']}" if info.get("copyright") else "",
                    f"authors: {info['authors']}" if info.get("authors") else "") if x)
                commit = src.get("commit", "")
                if src.get("kind") == "native":
                    parts += ["", f"ModernMath's own code, [formal/lean/{info['file']}, lines "
                              f"{info.get('start', info['line'])}–{info.get('end', info['line'])}]"
                              f"({formal.source_url(src, info)})" + (f" ({owner})" if owner else "")
                              + f", under the [{src['licence']}]({src['licence_url']})."]
                    continue
                parts += ["", f"Reproduced from {src['name']}, "
                          f"[{info['file']}, lines {info.get('start', info['line'])}–{info.get('end', info['line'])}]"
                          f"({formal.source_url(src, info)}), at commit "
                          f"[{commit[:7]}]({src['repository']}/tree/{commit})"
                          + (f" ({owner})" if owner else "")
                          + f", under the [{src['licence']}]({src['licence_url']})."]
        if not parts:
            return []
        where = " and ".join(dict.fromkeys(names))
        return [f":::{{dropdown}} Lean code in {where}"] + parts + [":::"]

    def block(self, label):
        d = self.deps.get(label, {"statement": [], "proof": []})
        rows = []
        if self.listing(d["statement"], label):
            rows.append("**Uses** " + self.listing(d["statement"], label))
        if self.listing(d["proof"], label):
            rows.append("**Its proof uses** " + self.listing(d["proof"], label))
        if self.listing(self.used_by.get(label, ()), label):
            rows.append("**Used by** " + self.listing(self.used_by[label], label))
        # (Every proof is under its statement, so no link to it is needed here.)
        last = []
        figs = [f"[Fig. {f['num']}](#{myst_label(f['label'])})"
                for f in self.illustrated.get(label, [])]
        if figs:
            last.insert(0, "Illustrated in " + " and ".join([", ".join(figs[:-1]), figs[-1]] if len(figs) > 1 else figs))
        last.append(f"[Proof tree]({SITE}/proof-tree/#tree={label})")
        file = self.st.get(label, {}).get("file")
        if file and depgraph.has_graph(file):
            last.append(f"[Dependency graph]({depgraph.graph_url(file, label)})")
            last.append(f"[Atlas]({atlas.atlas_url(label=label)})")
        if label in self.tags:
            tag = self.tags[label]
            last.append(f"[Tag {tag}]({SITE}/latex/tag/{tag}.html)")
        if label in FORMAL.links:
            rows.append(self.lean_row(label))
        cert = formal.certificates().get(label)
        if cert and not cert["stale"]:
            # ModernMath's own Lean proof, with its certificate (formal.read_certificates);
            # the LaTeX site's tag page shows it in full.
            row = f"**Certificate** {formal.certificate_phrase(cert)}"
            if label in self.tags:
                row += f" · [details]({SITE}/latex/tag/{self.tags[label]}.html#certificate)"
            rows.append(row)
        rows.append(" · ".join(last))
        # The flag of a result (latex/tools/status.py): the first row, shown as a chip, and
        # the colour of the box's edge.
        flag = self.flag.get(label)
        cls = "dep-links"
        if flag:
            rows.insert(0, f"[{result_status.LONG[flag]}]({SITE}/latex/status.html)")
            cls += f" flag-{flag}"
        code = self.lean_code(label)
        if code:
            # The folded Lean code inside the block: its fence needs one colon more.
            return ["::::{div}", f":class: {cls}", ""] + "\n\n".join(rows).split("\n") + [""] \
                + code + ["::::"]
        return [":::{div}", f":class: {cls}", ""] + "\n\n".join(rows).split("\n") + [":::"]


EQ_LABEL = re.compile(r"^(\s*\$\$)\s*\([\w:.-]+\)\s*$")
NAMED_PROOF = re.compile(r"^\s*\*Proof of \{prf:ref\}`[^`]+`\.?\*\.?\s*")


def strip_labels(body):
    """A copy of MyST lines without the labels of its displayed equations."""
    return [EQ_LABEL.sub(r"\1", line) for line in body]


def directives(lines):
    """The prf directives of a file: (kind, title, first line, first body line, end)."""
    i = 0
    while i < len(lines):
        m = DIRECTIVE.match(lines[i])
        if not m:
            i += 1
            continue
        j = i + 1
        while j < len(lines) and OPTION.match(lines[j]):
            j += 1
        end = j
        while end < len(lines) and lines[end].strip() != ":::":
            end += 1
        yield m.group(1), m.group(2).strip(), i, j, end
        i = end + 1


def unnamed(body):
    """The body of a proof without its "*Proof of X.*" title, if any."""
    body = list(body)
    k = next((n for n, line in enumerate(body) if line.strip()), None)
    if k is not None:
        body[k] = NAMED_PROOF.sub("", body[k], count=1)
    return body


def relocate(entries, ctx):
    """Read the statements and proofs that the folded proofs will show, and take out
    of each file the proofs that do not come straight after their statement: annotate()
    writes each of them under its statement (in its own file or another), and a short
    note stays where it was. Runs before annotate(), on all the entries."""
    pending = []
    for path in entries:
        stem = layout.stem_of_myst(path)
        lines = path.read_text().split("\n")
        if DONE in lines:
            continue
        expected = list(ctx.proofs.get(stem, []))
        cut = []  # (start, first body line, end, statement, proof label)
        for kind, title, i, j, end in directives(lines):
            body = lines[j:end]
            if kind != "proof":
                label = next((OPTION.match(x).group(2).strip() for x in lines[i + 1:j]
                              if OPTION.match(x).group(1) == "label"), "")
                tex = label.replace("-", ":", 1)
                tex = tex if tex in ctx.st else ctx.aliases.get(tex)
                if tex:
                    ctx.raw_statement[tex] = (kind, title, body)
                continue
            if not expected:
                continue
            target, lab, _, follows, _ = expected.pop(0)
            ctx.raw_proofs.setdefault(target, []).append(unnamed(body))
            if not follows:
                cut.append((i, j, end, target, lab))
        if not cut:
            continue
        for i, j, end, target, lab in reversed(cut):
            note = [":::{div}", ":class: moved-proof", "",
                    f"The proof of {ctx.ref(target)} is shown under its statement "
                    f"({{prf:ref}}`open it <{lab}>`).", ":::"]
            ctx.moved.setdefault(target, []).insert(0, (lab, unnamed(lines[j:end])))
            lines[i:end + 1] = note
        ctx.proofs[stem] = [p for p in ctx.proofs[stem] if p[3]]
        pending.append((path, lines))
    for path, lines in pending:
        path.write_text("\n".join(lines))
    return sum(len(v) for v in ctx.moved.values())


def annotate(path, ctx):
    """Numbers, proof labels and link blocks for one entry."""
    lines = path.read_text().split("\n")
    if DONE in lines:
        return 0, 0, []
    proofs = list(ctx.proofs.get(layout.stem_of_myst(path), []))
    out, numbered, linked, missing = [], 0, 0, []
    i = 0
    while i < len(lines):
        if FIGURE.match(lines[i]):
            j, options = i + 1, {}
            while j < len(lines) and OPTION.match(lines[j]):
                k, v = OPTION.match(lines[j]).groups()
                options[k] = v.strip()
                j += 1
            end = j
            while end < len(lines) and lines[end].strip() != ":::":
                end += 1
            fig = ctx.figures.get(options.get("name", options.get("label", "")))
            out += lines[i:j]
            if fig and "enumerator" not in options:
                out.append(f":enumerator: {fig['num']}")
            out += lines[j:end + 1]
            widget = fig and MYST / "widgets" / f"{fig['label'].split(':', 1)[-1]}.mjs"
            if widget and widget.exists():
                out += ["", f":::{{anywidget}} ../widgets/{widget.name}", "{}", ":::"]
            i = end + 1
            continue
        m = DIRECTIVE.match(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        kind, j, options = m.group(1), i + 1, {}
        while j < len(lines) and OPTION.match(lines[j]):
            k, v = OPTION.match(lines[j]).groups()
            options[k] = v.strip()
            j += 1
        opening = len(out)
        out += lines[i:j]
        end = j
        while end < len(lines) and lines[end].strip() != ":::":
            end += 1
        tex = options.get("label", "").replace("-", ":", 1)
        if kind == "proof":
            target, lab, _, follows, index = proofs.pop(0) if proofs else (None, None, None, False, None)
            if "label" not in options and lab:
                out.append(f":label: {lab}")
            # Every proof is folded under its statement (relocate() has moved the
            # others there), on every page.
            if "class" not in options:
                out.append(":class: dropdown")
            if "enumerated" not in options and "nonumber" not in options:
                out.append(":enumerated: false")
            cited = [b for u in ctx.cited.get(index, []) for b in [""] + ctx.cited_block(u)]
            if cited:
                # The statements and proofs it cites from the Proofs entries, inside
                # it: the outer fence needs one colon more than theirs.
                out[opening] = ":" + out[opening]
                out += lines[j:end] + cited + ["::::"]
            else:
                out += lines[j:end + 1]
        else:
            if "label" in options and "enumerator" not in options:
                if tex in ctx.numbers:
                    out.append(f":enumerator: {ctx.numbers[tex]}")
                    numbered += 1
                else:
                    missing.append(options["label"])
            out += lines[j:end + 1]
            label = tex if tex in ctx.st else ctx.aliases.get(tex)
            if label:
                out += [""] + ctx.block(label)
                linked += 1
                # Its proofs that the sources give elsewhere (relocate()), folded.
                for lab, body in ctx.moved.get(label, []):
                    out += ["", ":::{prf:proof}", f":label: {lab}", ":class: dropdown",
                            ":enumerated: false"] + body + [":::"]
        i = end + 1
    proved = ctx.proved_block(layout.stem_of_myst(path))
    if proved:
        # Before the first subsection (and the label line above its heading).
        k = next((n for n, line in enumerate(out) if line.startswith("## ")), len(out))
        if k and re.match(r"^\(.+\)=$", out[k - 1]):
            k -= 1
        out[k:k] = proved
    out += ["", DONE]
    path.write_text("\n".join(out))
    if proofs:
        missing.append(f"{len(proofs)} LaTeX proofs of {layout.stem_of_myst(path)} without a MyST twin")
    return numbered, linked, missing


def check_proofs(path, ctx):
    """The proof labels taken from the LaTeX twins, against the MyST text: each MyST
    proof should follow its statement or name it in its title."""
    lines, expected = path.read_text().split("\n"), list(ctx.proofs.get(layout.stem_of_myst(path), []))
    if DONE in lines:  # already annotated (and its proofs moved): nothing to check
        return []
    last, odd = None, []
    for k, line in enumerate(lines):
        m = DIRECTIVE.match(line)
        if not m:
            lab = OPTION.match(line)
            if lab and lab.group(1) == "label" and not lab.group(2).startswith("proof-"):
                last = lab.group(2).strip().replace("-", ":", 1)
            continue
        if m.group(1) == "proof" and expected:
            target = expected.pop(0)[0]
            # A proof away from its statement names it: "*Proof of {prf:ref}`thm-x`.*"
            first = next((x for x in lines[k + 1:k + 6] if x.strip() and not OPTION.match(x)), "")
            named = re.findall(r"prf:ref\}`([^`<]+)`", m.group(2) + " " + first.split(".*")[0])
            if target != last and myst_label(target) not in [n.strip() for n in named]:
                odd.append(f"{layout.stem_of_myst(path)}: proof of {target} follows {last}")
    return odd


def plain_titles(paths):
    """Write the maths in each page's title in Unicode; the titles changed."""
    changed = []
    for path in paths:
        lines = path.read_text().split("\n")
        for i, line in enumerate(lines):
            if line.startswith("# "):
                if site_map.untex(line) != line:
                    lines[i] = site_map.untex(line)
                    path.write_text("\n".join(lines))
                    changed.append(lines[i][2:])
                break
    return changed


def plain_bibliography():
    """Point the build at copies of the .bib files with their maths in Unicode."""
    yml = MYST / "myst.yml"
    text = yml.read_text()
    if not BIBLIOGRAPHY.search(text):
        return False
    PLAIN_BIBLIOGRAPHY.mkdir(exist_ok=True)

    def plain(m):
        name = m.group(2)
        copy = PLAIN_BIBLIOGRAPHY / f"{name}.bib"
        copy.write_text(site_map.untex((ROOT / "references" / f"{name}.bib").read_text(),
                                       superscripts=False))
        return f"{m.group(1)}- {copy}"
    yml.write_text(BIBLIOGRAPHY.sub(plain, text))
    return True


def grouped_toc():
    """Group the entries of each area under its sub-areas in the table of contents of
    myst.yml (the sidebar), as the strands of part.tex do; the file itself lists each
    area's entries by pattern, so that a new entry needs no line there."""
    yml = MYST / "myst.yml"
    text = yml.read_text()
    start, end = text.index("  toc:\n"), text.index("  exclude:\n")
    if "        - title:" in text[start:end]:
        return False
    starts = dict(layout.strands())
    # Pages at the top of the folder other than the front page (the guide) stay where
    # myst.yml puts them, after the front page and before the areas.
    pages = re.findall(r"^    - file: ((?!index\.md$)[^/\n]+\.md)$", text[start:end], re.M)
    rows = ["  toc:", "    - file: index.md"] + [f"    - file: {page}" for page in pages]
    group = None
    for stem in layout.stems():
        if stem == layout.FRONT:
            continue
        if stem.endswith("/00-about"):
            rows += [f"    - file: {layout.myst_rel(stem)[len('myst/'):]}", "      children:"]
            continue
        if stem in starts:
            group = starts[stem]
            rows += [f"        - title: {json.dumps(group, ensure_ascii=False)}", "          children:"]
        rows.append(f"            - file: {layout.myst_rel(stem)[len('myst/'):]}")
    yml.write_text(text[:start] + "\n".join(rows) + "\n" + text[end:])
    return True


def main():
    src = site_map.read(ROOT / "latex")
    ctx = Context(src)
    entries = [ROOT / layout.myst_rel(s) for s in layout.stems() if not layout.is_intro(s)]
    intros = [ROOT / layout.myst_rel(s) for s in layout.stems() if layout.is_intro(s) and s != layout.FRONT]
    odd = [x for path in entries for x in check_proofs(path, ctx)]
    if not odd:
        print(f"Moved {relocate(entries, ctx)} proofs under their statements")
    total_n = total_l = 0
    missing = []
    for path in entries:
        n, l, lost = annotate(path, ctx)
        total_n += n
        total_l += l
        missing += lost
    print(f"Numbered {total_n} MyST statements as in the LaTeX version and linked {total_l}")
    if missing:
        print("Not matched with the LaTeX version:", ", ".join(missing))
    if odd:
        print("Proofs to check (labels follow the LaTeX order):", "; ".join(odd))
    if missing or odd:
        # The two versions have drifted apart: fail, so that it is fixed before merging.
        sys.exit(1)

    # The banner of each area under the title of its introduction, a light and a dark
    # version switched in encyclopaedia.css (tools/art/area_art.py draws them).
    banners = 0
    for path in intros:
        code, slug = path.parent.name[:2], path.parent.name[3:]
        if not (ROOT / "images" / "modernmath" / "art" / "areas" / f"{slug}-banner.svg").is_file():
            continue
        lines = path.read_text().split("\n")
        if any("mm-area-banner" in line for line in lines):
            continue
        title = next(i for i, line in enumerate(lines) if line.startswith("# "))
        name = lines[title][2:].strip()
        block = []
        for suffix, theme in (("", "light"), ("-dark", "dark")):
            block += ["", f"```{{image}} ../../images/modernmath/art/areas/{slug}-banner{suffix}.svg",
                      f":alt: The area {name}: its code {code} in MSC2020, beside a network of nodes.",
                      f":class: mm-area-banner mm-area-banner-{theme}", "```"]
        lines[title + 1:title + 1] = block
        path.write_text("\n".join(lines))
        banners += 1
    print(f"Put the banners of {banners} areas under their titles")

    index = MYST / "index.md"
    text = index.read_text()
    if MARK in text:
        data = json.dumps({"data": site_map.map_data(src, "myst")}, ensure_ascii=False)
        # The map is wider than the text: it runs into the right margin, which the
        # front page leaves free (`site: hide_outline` in its front matter).
        block = ("## The areas\n\n"
                 ":::{anywidget} ./widgets/encyclopaedia-map.mjs\n"
                 ":class: col-page-right\n" + data + "\n:::")
        text = text.replace(MARK, block, 1)
        print("Drew the map of the encyclopaedia in index.md")
    if SEARCH_MARK in text:
        text = text.replace(SEARCH_MARK, ":::{anywidget} ./widgets/search-box.mjs\n{}\n:::", 1)
        print("Put the search box on the front page")
    if EXPLORE_MARK in text:
        text = text.replace(EXPLORE_MARK, explore_cards(), 1)
        print("Put the cards of the views of ModernMath on the front page")
    index.write_text(text)

    # The root of the tree of ModernMath is the home page: list its children, the
    # areas of MSC2020 (msc/tools/pages.py writes a page for every node at /msc/).
    text = index.read_text()
    sys.path.insert(0, str(ROOT / "msc" / "tools"))
    import pages as msc_pages  # noqa: E402  (msc/tools/pages.py)
    if AREAS in text:
        index.write_text(text.replace(AREAS, msc_pages.areas_markdown(), 1))
        print("Listed the areas of MSC2020, the children of the root, in index.md")

    # Each entry is a node of the tree (rank 4): under its title, its place in the
    # tree, from the root down to the subject of its primary MSC2020 code.
    tree = msc_pages.Tree()
    placed = 0
    for path in entries:
        lines = path.read_text().split("\n")
        if PLACE in lines:
            continue
        title = next(i for i, line in enumerate(lines) if line.startswith("# "))
        lines[title + 1:title + 1] = ["", PLACE, "", msc_pages.place_markdown(tree, layout.stem_of_myst(path))]
        path.write_text("\n".join(lines))
        placed += 1
    print(f"Showed the place in the tree of ModernMath of {placed} entries")

    # The Proofs entries are proofs sections: a label under the title (after the
    # place in the tree) says so and names the sections whose results they prove, as
    # on the LaTeX site (latex/tools/postprocess.py).
    labelled = 0
    proof_files = site_map.proof_entries(src)
    for path in entries:
        stem = layout.stem_of_myst(path)
        lines = path.read_text().split("\n")
        if stem not in proof_files or PROOFS_MARK in lines:
            continue
        k = next(i for i, line in enumerate(lines) if line.startswith("# ")) + 1
        if PLACE in lines:
            k = lines.index(PLACE) + 3
        targets = [f"[](#{t.replace(':', '-', 1)})" for t in site_map.proofs_label_targets(src, stem)]
        text = "This page holds full proofs."
        if targets:
            text = ("This page holds in full the proofs of results stated in "
                    + (", ".join(targets[:-1]) + " and " + targets[-1] if len(targets) > 1 else targets[0])
                    + ", which also show them under their statements.")
        lines[k:k] = ["", PROOFS_MARK, ":::{div}", ":class: proofs-section", "",
                      f"**{site_map.PROOFS_LABEL}** {text}", ":::"]
        path.write_text("\n".join(lines))
        labelled += 1
    print(f"Labelled {labelled} Proofs entries as proofs sections")

    titles = plain_titles([index] + intros + entries)
    if titles:
        print("Wrote the maths in Unicode in the titles:", "; ".join(titles))
    if grouped_toc():
        print("Grouped the entries of each area by sub-area in the table of contents")
    if plain_bibliography():
        print(f"The build reads the bibliography with its maths in Unicode, from {PLAIN_BIBLIOGRAPHY}/")


if __name__ == "__main__":
    main()
