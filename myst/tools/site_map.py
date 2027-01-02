#!/usr/bin/env python3
"""Number the MyST statements as in the LaTeX version, link each statement to what
it rests on and what uses it, and write the menu of the site and the lists of the front page.

Run by the build workflow, before `myst build`, on the checked-out working copy
(the workflow restores the files afterwards). The files in the repository never
contain what it adds, so authors do not maintain it. Running it twice does
nothing the second time.

  * Every statement whose label has a LaTeX twin gets that twin's number, as
    `:enumerator: 18A05.1.2` (the second statement of Page 18A05.1), so that both
    versions number it alike and a reference from another page reads "Proposition
    18A05.1.2" rather than "Proposition 1".
    Proofs are left unnumbered, as in the LaTeX version.
  * Every proof gets a label, proof-<label of the statement it proves>, taken
    from its LaTeX twin (the proofs of a page come in the same order in both
    versions).
  * After every statement comes a short block of links, from the \\uses lists of
    the LaTeX sources: what the statement and its proof use, what uses it, its tag
    and its proof tree. The block also gives the sources of the statement, from its
    \\origin line and the lines like it (latex/tools/statement_sources.py).
  * Every figure gets its LaTeX twin's number, and the statements its proof
    illustrates (\\illustrates in the LaTeX source) name it in their links. A
    figure fig-NAME is followed by its interactive version, widgets/NAME.mjs,
    when there is one.
  * Every proof is shown under its statement, folded (`:class: dropdown`), so that
    the statements can be scanned. A proof that the sources give elsewhere (a proof
    that a preprint gives after the lemmas it uses) is moved under its statement, and
    a short note stays where it was (relocate()). A proof cites the statements it uses
    by link, as everywhere in ModernMath.
  * The line "% areas-of-modernmath" in index.md becomes the list of the areas of
    MSC2020, the children of the root of the tree of ModernMath (msc/tools/pages.py).
  * The table of contents in myst.yml lists each area's pages by pattern; the
    sidebar, the menu of the site, groups them by sub-area of MSC2020, as the strands
    of the area's part.tex do, and within a sub-area by subject, the full code of
    MSC2020 that is the page's primary code (msc/entries.tsv). A sub-area lists all
    its subjects; one that holds no page links to its place in the tree (menu()).
  * The {toctree} at the end of the front page and of the introduction of each area is left
    out: it lists the pages of the area for Sphinx and for the Markdown copies, but mystmd
    would list all the areas there, as the sidebar does (without_toctree()).
  * Under the title of every page comes a dropdown with its label, its primary and
    secondary MSC2020 codes, its place in the tree of ModernMath, and its dependency graph, with
    links to its place in the dependency graph of its area and in the atlas; the
    introduction of an area that holds pages has the same, for the area
    (msc/tools/pages.py). The theme shows the path from the root to its subject above
    the title, as the menu has it.
  * The line "% search-of-modernmath" in index.md becomes the search box of
    widgets/search-box.mjs, which loads the search of every view (/search/search.js,
    latex/tools/search.py).
  * mystmd shows page titles (in the heading, the sidebar, the breadcrumbs, the
    links to other pages and the browser tab) and the titles in its
    bibliographies as plain text, so maths there would appear as raw TeX. Each
    page title gets its maths in Unicode ("S∞"), and the build reads a copy of
    references.bib with the same change, kept in the temporary folder: the LaTeX
    version uses references.bib as it is. In the copy the name of every journal is
    also marked so that mystmd shows it as written, not in English title case
    (journals_as_written()), and family names such as "von Neumann" are kept whole
    (names_in_full()).

It fails (and the build with it) if the two versions of a page do not have the same
statements, of the same kinds and in the same order, or the same number of proofs, or if
its proofs do not follow the LaTeX order (check_statements(), check_proofs()).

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
import proof_groups  # noqa: E402
import site_map  # noqa: E402  (latex/tools/site_map.py)
import layout  # noqa: E402  (latex/tools/layout.py)
sys.path.insert(0, str(ROOT / "formal" / "tools"))
import formal  # noqa: E402  (formal/tools/formal.py)
import status as result_status  # noqa: E402  (latex/tools/status.py)
import depgraph  # noqa: E402  (latex/tools/depgraph.py)
import atlas  # noqa: E402  (latex/tools/atlas.py)
import statement_sources  # noqa: E402  (latex/tools/statement_sources.py)
sys.path.insert(0, str(ROOT / "msc" / "tools"))
import pages as msc_pages  # noqa: E402  (msc/tools/pages.py)

SITE = layout.SITE
FORMAL = formal.Formal()
SEARCH_MARK = "% search-of-modernmath"
EXPLORE_MARK = "% explore-modernmath"
AREAS = "% areas-of-modernmath"
TOCTREE = re.compile(r"\n*^```\{toctree\}\n(?:(?!```).*\n)*```$", re.M)

# The cards on the front page that lead to the views of ModernMath, each with its
# artwork (images/modernmath/art; see AGENTS.md): title, address, image, one line.
EXPLORE = [
    ("Search", f"{SITE}/search/", "explore-search.jpg",
     "Statements by title, tag, number, or the words of their text; pages, areas, "
     "and classes of MSC2020."),
    ("Dependency graphs", f"{SITE}/depgraph/", "explore-dependency-graphs.jpg",
     "For each area: its pages, one page, or one statement with what it rests on "
     "and what rests on it."),
    ("Proof trees", f"{SITE}/proof-tree/", "explore-proof-trees.jpg",
     "The dependency graph of the whole encyclopaedia, with the main results at the top."),
    ("Atlas", f"{SITE}/atlas/", "explore-atlas.jpg",
     "Every statement on one map: what is formalised at the centre, the rest farther "
     "out the more of what it rests on remains to be formalised."),
    ("LaTeX version and PDF", f"{SITE}/latex/", "explore-latex.jpg",
     "A permanent tag for every definition, theorem, and remark, and a PDF of the "
     "whole work."),
    ("Formalisation", f"{SITE}/latex/formalisation.html", "explore-formalisation.jpg",
     "Links to Lean declarations and coverage from Mathlib and Tau Ceti."),
]


def explore_cards():
    """The grid of cards for EXPLORE_MARK (mystmd only: the Sphinx check never sees it):
    two to a row on a phone, three on wider screens, so that the six fill two rows."""
    out = ["::::{grid} 2 3 3 3", ":class: mm-explore", ""]
    for title, url, image, line in EXPLORE:
        out += [f":::{{card}} {title}", f":link: {url}",
                f"![{title} of ModernMath](../images/modernmath/art/{image})", "^^^", line, ":::", ""]
    return "\n".join(out + ["::::"])
DONE = "% statement-links"
DIRECTIVE = re.compile(r"^:::\{prf:(\w+)\}(.*)$")
FIGURE = re.compile(r"^:::\{figure\}")
OPTION = re.compile(r"^:(\w+):\s*(.*)$")
ABBR = {"definition": "Def.", "theorem": "Thm.", "proposition": "Prop.", "corollary": "Cor.",
        "lemma": "Lem.", "conjecture": "Conj.", "example": "Ex.", "remark": "Rem."}
LONGEST = 12  # longer lists end with a link to the tag page
BIBLIOGRAPHY = re.compile(r"^(\s*)- \.\./references/([\w-]+)\.bib$", re.M)
PLAIN_BIBLIOGRAPHY = Path(tempfile.gettempdir()) / "modernmath-references"
JOURNAL = re.compile(r"^(\s*journal(?:title)?\s*=\s*)\{", re.M | re.I)
PEOPLE = re.compile(r"^(\s*(?:author|editor)\s*=\s*)\{", re.M | re.I)
PARTICLE = re.compile(r"^(\s*)([a-z][^,]*)(?=,)")  # "von Neumann" in "von Neumann, John"
NOCASE = '<span class="nocase">{}</span>'  # citeproc leaves the case of this text alone


def myst_label(label):
    return label.replace(":", "-", 1)


class Context:
    def __init__(self, src):
        self.st = {s["label"]: s for s in src["statements"]}
        self.numbers = {l: s["num"] for l, s in self.st.items()}
        self.order = {l: i for i, l in enumerate(self.st)}  # their places in the document
        self.aliases = src["aliases"]
        self.numbers.update({a: self.numbers[l] for a, l in self.aliases.items()})
        self.deps = src["deps"]
        self.components = proof_groups.classify(src)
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
        # Every proof is shown, folded, under its statement: the proofs that do not
        # come straight after it in the sources are moved there (relocate()).
        self.relocated = site_map.relocated(src)
        self.moved = {}        # statement -> [(proof label, body lines)], filled by relocate()
        self.entry_label = {e["n"]: e["label"] for e in src["entries"]}
        self.flag = result_status.classify(src, FORMAL.links)
        self.src = src
        self.figures = {myst_label(f["label"]): f for f in src["figures"] if f["label"]}
        self.illustrated = {}
        for f in src["figures"]:
            for target in f["illustrates"]:
                self.illustrated.setdefault(target, []).append(f)
        self.tags = {}
        for line in (ROOT / "latex" / "tags").read_text(encoding="utf-8").splitlines():
            parts = line.split()
            if len(parts) == 2 and not line.startswith("#"):
                self.tags[parts[1]] = parts[0]

    def ref(self, label):
        s = self.st[label]
        return f"{{prf:ref}}`{ABBR.get(s['kind'], s['kind'])} {s['num']} <{myst_label(label)}>`"

    def listing(self, labels, label):
        keys = sorted((l for l in labels if l in self.st and l != label),
                      key=self.order.get)
        shown = ", ".join(self.ref(l) for l in keys[:LONGEST])
        if len(keys) > LONGEST and label in self.tags:
            shown += f", [and {len(keys) - LONGEST} more]({SITE}/latex/tag/{self.tags[label]}.html)"
        return shown

    def lean_row(self, label):
        """The formalisations of a statement (formal/), as on the LaTeX site. A declaration
        of Mathlib or Tau Ceti is pointed to, by its documentation and its source at the
        pinned commit, not reproduced."""
        parts = []
        for l in FORMAL.links[label]:
            src = FORMAL.sources[l["source"]]
            native = l["source"] == "modernmath"
            decls = []
            for d in l["decls"]:
                text = f"[`{d}`]({FORMAL.decl_url(l['source'], d)})"
                info = FORMAL.info(l["source"], d)
                if native:
                    text += f" ({formal.flags_markdown(FORMAL.flags(l['source'], d)[1:])})"
                elif info.get("file") and src.get("docs"):
                    text += f" ([source]({formal.source_url(src, info)}))"
                decls.append(text)
            provenance = "native" if native else "imported"
            if l["source"] == "paperformalizer":
                provenance = "does not certify the result"
            parts.append(f"*{formal.MATCHES[l['match']]}* in {src['name']} "
                         f"({provenance}): {', '.join(decls)}")
        row = "**Lean** " + "; ".join(parts)
        if label in self.tags:
            row += f" · [details]({SITE}/latex/tag/{self.tags[label]}.html#formalisation)"
        return row

    def lean_code(self, label):
        """The Lean code of ModernMath's own declarations linked to a statement, folded,
        each with its credit, as on the LaTeX site. The code of Mathlib and Tau Ceti is not
        copied: lean_row() points to it."""
        parts = []
        for l in FORMAL.links.get(label, []):
            src = FORMAL.sources[l["source"]]
            if src.get("kind") != "native":
                continue
            for d in l["decls"]:
                info = FORMAL.info(l["source"], d)
                code = formal.code_of(info)
                if not info.get("file") or not code:
                    continue
                fence = "`" * max([3] + [len(r) + 1 for r in re.findall(r"`+", code)])
                flags = formal.flags_markdown(FORMAL.flags(l["source"], d))
                flags = flags.replace(src["name"], f"{src['name']}, native", 1)
                parts += ["", f"**`{d}`** ({formal.MATCHES[l['match']]}; {flags})", "", f"{fence}lean"] \
                    + code.split("\n") + [fence]
                owner = "; ".join(x for x in (
                    f"Copyright (c) {info['copyright']}" if info.get("copyright") else "",
                    f"authors: {info['authors']}" if info.get("authors") else "") if x)
                parts += ["", f"ModernMath's own code, [formal/lean/{info['file']}, lines "
                          f"{info.get('start', info['line'])}–{info.get('end', info['line'])}]"
                          f"({formal.source_url(src, info)})" + (f" ({owner})" if owner else "")
                          + f", under the [{src['licence']}]({src['licence_url']})."]
        if not parts:
            return []
        return [":::{dropdown} Lean code in ModernMath"] + parts + [":::"]

    def block(self, label):
        """The box after a statement. Its flag shows; the rest, which readers open when
        they want it and programs read in the page as it is, is folded: what the statement
        and its proof use, what uses it, its formalisations and ModernMath's own Lean
        code, its certificate, its sources, and the links to its other views."""
        d = self.deps.get(label, {"statement": [], "proof": []})
        rows = []
        if self.listing(d["statement"], label):
            rows.append("**Uses** " + self.listing(d["statement"], label))
        parts = self.components.get(label, [])
        if len(parts) > 1:
            for part in parts:
                inputs = self.listing(part["uses"], label) or "No direct inputs listed."
                rows.append(f'**Route {part["route"]}, P{part["index"]} ({part["title"]})** {inputs}')
        elif inputs := self.listing(parts[0]["uses"] if parts else d["proof"], label):
            rows.append("**Its proof uses** " + inputs)
        if self.listing(self.used_by.get(label, ()), label):
            rows.append("**Used by** " + self.listing(self.used_by[label], label))
        # (Every proof is under its statement, so no link to it is needed here.)
        last = []
        figs = [f"[Fig. {f['num']}](#{myst_label(f['label'])})"
                for f in self.illustrated.get(label, [])]
        if figs:
            last.insert(0, "Illustrated in " + layout.series(figs))
        last.append(f"[Proof tree]({SITE}/proof-tree/#tree={label})")
        file = self.st.get(label, {}).get("file")
        if file and depgraph.has_graph(file):
            last.append(f"[Dependency graph]({depgraph.graph_url(file, label)})")
            last.append(f"[Atlas]({atlas.atlas_url(label=label)})")
        if label in self.tags:
            tag = self.tags[label]
            last.append(f"[Explore]({SITE}/explore/#tag={tag})")
            last.append(f"[Tag {tag}]({SITE}/latex/tag/{tag}.html)")
        lean = label in FORMAL.links
        if lean:
            rows.append(self.lean_row(label))
        cert = formal.certificates().get(label)
        if cert and cert["current"]:
            # ModernMath's own Lean proof, with its certificate, when it is current:
            # authenticated at this build, not stale, consistent (formal.read_certificates);
            # the LaTeX site's tag page shows it in full.
            row = f"**Certificate** {formal.certificate_phrase(cert)}"
            if label in self.tags:
                row += f" · [details]({SITE}/latex/tag/{self.tags[label]}.html#certificate)"
            rows.append(row)
        literature = statement_sources.rows(self.st.get(label, {}).get("text", ""))
        rows += [f"**{title}** {statement_sources.myst(row)}" for title, row in literature]
        rows.append(" · ".join(last))
        code = self.lean_code(label)
        # The folded part; a block inside it (the Lean code) needs one colon fewer.
        colons = "::::" if code else ":::"
        fold = [f"{colons}{{dropdown}} {site_map.links_summary(lean or bool(cert), literature)}", ""] \
            + "\n\n".join(rows).split("\n") + ([""] + code if code else []) + [colons]
        # The flag of a result (latex/tools/status.py): shown as a chip above the fold, and
        # the colour of the box's edge.
        flag = self.flag.get(label)
        cls = "dep-links"
        head = []
        if flag:
            head = [f"[{result_status.LONG[flag]}]({SITE}/latex/status.html)", ""]
            cls += f" flag-{flag}"
        outer = colons + ":"
        return [f"{outer}{{div}}", f":class: {cls}", ""] + head + fold + [outer]


NAMED_PROOF = re.compile(r"^\s*\*Proof of \{prf:ref\}`[^`]+`\.?\*\.?\s*")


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
    """Take out of each file the proofs that do not come straight after their
    statement: annotate() writes each of them under its statement (in its own file or
    another), and a short note stays where it was. Runs before annotate(), on all the
    entries."""
    pending = []
    for path in entries:
        stem = layout.stem_of_myst(path)
        lines = path.read_text(encoding="utf-8").split("\n")
        if DONE in lines:
            continue
        expected = list(ctx.proofs.get(stem, []))
        cut = []  # (start, first body line, end, statement, proof label)
        for kind, title, i, j, end in directives(lines):
            if kind != "proof" or not expected:
                continue
            target, lab, _, follows, _ = expected.pop(0)
            if not follows or len(ctx.components.get(target, [])) > 1:
                cut.append((i, j, end, target, lab, follows))
        if not cut:
            continue
        for i, j, end, target, lab, follows in reversed(cut):
            note = [":::{div}", ":class: moved-proof", "",
                    f"The proof of {ctx.ref(target)} is shown under its statement "
                    f"({{prf:ref}}`open it <{lab}>`).", ":::"]
            ctx.moved.setdefault(target, []).insert(0, (lab, unnamed(lines[j:end])))
            lines[i:end + 1] = [] if follows else note
        ctx.proofs[stem] = [p for p in ctx.proofs[stem] if p[3] and len(ctx.components.get(p[0], [])) < 2]
        pending.append((path, lines))
    for target, blocks in ctx.moved.items():
        if len(blocks) > 1:
            base = "proof-" + myst_label(target)
            blocks.sort(key=lambda item: 1 if item[0] == base else int(item[0][len(base)+1:]))
    for path, lines in pending:
        path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return sum(len(v) for v in ctx.moved.values())


def annotate(path, ctx):
    """Numbers, proof labels and link blocks for one entry."""
    lines = path.read_text(encoding="utf-8").split("\n")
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
        out += lines[i:j]
        end = j
        while end < len(lines) and lines[end].strip() != ":::":
            end += 1
        tex = options.get("label", "").replace("-", ":", 1)
        if kind == "proof":
            target, lab, _, follows, _ = proofs.pop(0) if proofs else (None, None, None, False, None)
            if "label" not in options and lab:
                out.append(f":label: {lab}")
            # Every proof is folded under its statement (relocate() has moved the
            # others there), on every page.
            if "class" not in options:
                out.append(":class: dropdown")
            if "enumerated" not in options and "nonumber" not in options:
                out.append(":enumerated: false")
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
    out += ["", DONE]
    path.write_text("\n".join(out), encoding="utf-8", newline="\n")
    if proofs:
        missing.append(f"{len(proofs)} LaTeX proofs of {layout.stem_of_myst(path)} without a MyST twin")
    return numbered, linked, missing


def check_statements(path, ctx):
    """The kinds and labels of the statements of a page, and the number of its proofs,
    against its LaTeX twin, in both directions: a statement or a proof that only one
    version has, a change of kind and a change of order are each reported."""
    stem, lines = layout.stem_of_myst(path), path.read_text(encoding="utf-8").split("\n")
    if DONE in lines:
        return []
    myst, proofs = [], 0
    for kind, _, i, j, _ in directives(lines):
        if kind == "proof":
            proofs += 1
            continue
        options = dict(OPTION.match(x).groups() for x in lines[i + 1:j])
        myst.append((kind, options.get("label", "without a label").strip().replace("-", ":", 1)))
    tex = [(s["kind"], s["label"]) for s in ctx.st.values() if s["file"] == stem]
    odd = [f"{stem}: {name} only in {where}"
           for mine, other, where in ((myst, tex, "MyST"), (tex, myst, "LaTeX"))
           for name in (" ".join(x) for x in mine if mine.count(x) > other.count(x))]
    if not odd and myst != tex:
        k = next(n for n, pair in enumerate(zip(myst, tex)) if pair[0] != pair[1])
        odd.append(f"{stem}: {myst[k][1]} stands where LaTeX has {tex[k][1]}")
    if proofs != len(ctx.proofs.get(stem, [])):
        odd.append(f"{stem}: {proofs} MyST proofs, {len(ctx.proofs.get(stem, []))} LaTeX proofs")
    return odd


def check_proofs(path, ctx):
    """The proof labels taken from the LaTeX twins, against the MyST text: each MyST
    proof should follow its statement or name it in its title, and a title that names
    statements should name that one."""
    lines, expected = path.read_text(encoding="utf-8").split("\n"), list(ctx.proofs.get(layout.stem_of_myst(path), []))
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
            title = first.split(".*")[0] if first.lstrip().startswith("*Proof") else ""
            named = [n.strip() for n in re.findall(r"prf:ref\}`(?:[^`<]*<)?([^`<>]+)>?`", m.group(2) + " " + title)]
            if myst_label(target) not in named and (named or target != last):
                odd.append(f"{layout.stem_of_myst(path)}: proof of {target} follows {last}"
                           + (f" and names {', '.join(named)}" if named else ""))
    return odd


def plain_titles(paths):
    """Write the maths in each page's title in Unicode; the titles changed."""
    changed = []
    for path in paths:
        lines = path.read_text(encoding="utf-8").split("\n")
        for i, line in enumerate(lines):
            if line.startswith("# "):
                if site_map.untex(line) != line:
                    lines[i] = site_map.untex(line)
                    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
                    changed.append(lines[i][2:])
                break
    return changed


def journals_as_written(bib):
    """The .bib text with the name of every journal marked so that mystmd shows it as written.

    mystmd writes its bibliographies in the APA style of citation-js, which puts the name
    of a journal in English title case: "Journal Für Die Reine Und Angewandte Mathematik",
    "Bulletin de La Société Mathématique de France". Braces in the .bib file do not stop
    it (citation-js drops them), and a langid field would give the language of the paper,
    not of the journal. The .bib files write each name as the journal does, so the copies
    mark every name as text whose case citeproc must not change."""
    out, i = [], 0
    for m in JOURNAL.finditer(bib):
        name, end = site_map.balanced(bib, m.end() - 1)
        out += [bib[i:m.end()], NOCASE.format(name), "}"]
        i = end
    return "".join(out) + bib[i:]


def names_in_full(bib):
    """The .bib text with every family name that begins with a small letter in braces.

    citation-js takes "von" in "von Neumann, John" for a particle, not for a part of the
    family name, and mystmd leaves the particle out of a citation: "Neumann, 1936". In
    braces "von Neumann" is one name. The list of references is the same either way."""
    out, i = [], 0
    for m in PEOPLE.finditer(bib):
        people, end = site_map.balanced(bib, m.end() - 1)
        out += [bib[i:m.end()], *(PARTICLE.sub(r"\1{\2}", name)
                                  for name in re.split(r"(\s+and\s+)", people)), "}"]
        i = end
    return "".join(out) + bib[i:]


def plain_bibliography():
    """Point the build at copies of the .bib files with their maths in Unicode, the
    names of the journals as written and the family names whole."""
    yml = MYST / "myst.yml"
    text = yml.read_text(encoding="utf-8")
    if not BIBLIOGRAPHY.search(text):
        return False
    PLAIN_BIBLIOGRAPHY.mkdir(exist_ok=True)

    def plain(m):
        name = m.group(2)
        copy = PLAIN_BIBLIOGRAPHY / f"{name}.bib"
        bib = (ROOT / "references" / f"{name}.bib").read_text(encoding="utf-8")
        bib = names_in_full(journals_as_written(site_map.untex(bib, superscripts=False)))
        copy.write_text(bib, encoding="utf-8", newline="\n")
        return f"{m.group(1)}- {copy}"
    yml.write_text(BIBLIOGRAPHY.sub(plain, text), encoding="utf-8", newline="\n")
    return True


def subject_url(code):
    """The page of a class of MSC2020 in the tree of ModernMath (msc/tools/pages.py)."""
    return f"{SITE}/msc/{code}/"


def menu(text, tree):
    """The text of myst.yml with its table of contents (the sidebar, the menu of the site)
    in the tree of ModernMath: each area's entries grouped under its sub-areas, as the
    strands of part.tex do, and within a sub-area under its subjects, the full codes of
    MSC2020. A sub-area lists every subject of MSC2020 under it, in the order of MSC2020:
    a subject opens the entries whose primary code it is (msc/entries.tsv), in the order
    of part.tex, and a subject that holds no entry links to its page in the tree. None
    when the table is grouped already. The file itself lists each area's entries by
    pattern, so that a new entry needs no line there.

    tree is msc/tools/pages.py's Tree, whose reading of msc/entries.tsv has checked that
    every entry has one primary code, in the strand of its sub-area. The menu itself is
    menu() of msc/tools/pages.py, which the LaTeX site shows too (latex/tools/menu.py). An
    area opens its page in the tree, with its introduction first under it, and its sub-areas
    open theirs (menu_page() there)."""
    start, end = text.index("  toc:\n"), text.index("  exclude:\n")
    if "        - title:" in text[start:end]:
        return None

    def rel(stem):
        return layout.myst_rel(stem)[len("myst/"):]

    def quoted(title):
        return json.dumps(title, ensure_ascii=False)

    # Pages at the top of the folder other than the front page (the guide) stay where
    # myst.yml puts them, after the front page and before the areas.
    pages = re.findall(r"^    - file: ((?!index\.md$)[^/\n]+\.md)$", text[start:end], re.M)
    rows = ["  toc:", "    - file: index.md"] + [f"    - file: {page}" for page in pages]
    for intro, subs in msc_pages.menu(tree):
        part = layout.part_of(intro)
        rows += [f"    - title: {quoted(layout.PART_TITLE[part])}", f"      url: {subject_url(msc_pages.menu_page(part))}",
                 "      children:", "        - title: Introduction", f"          file: {rel(intro)}"]
        for title, subjects in subs:
            rows += [f"        - title: {quoted(title)}",
                     f"          url: {subject_url(msc_pages.menu_page(part, title.split()[0]))}"]
            if not subjects:
                continue  # a sub-area with no entries, which only opens its page
            rows.append("          children:")
            for code, held in subjects:
                rows.append(f"            - title: {quoted(msc_pages.class_title(tree, code))}")
                if held:
                    rows.append("              children:")
                    rows += [f"                - file: {rel(s)}" for s in held]
                else:
                    rows.append(f"              url: {subject_url(code)}")
    return text[:start] + "\n".join(rows) + "\n" + text[end:]


def grouped_toc(tree):
    """Write the menu of the site into myst.yml (menu()); whether it changed."""
    yml = MYST / "myst.yml"
    text = menu(yml.read_text(encoding="utf-8"), tree)
    if text is None:
        return False
    yml.write_text(text, encoding="utf-8", newline="\n")
    return True


def below_banner(lines, title):
    """The line after the title of an area's introduction, or after the area's banner that
    main() puts under the title (the {image} blocks with the class mm-area-banner), so that
    the banner comes first, as a chapter opener."""
    at = title + 1
    while True:
        k = at
        while k < len(lines) and not lines[k].strip():
            k += 1
        if k < len(lines) and lines[k].startswith("```{image}"):
            end = next((m for m in range(k + 1, len(lines)) if lines[m].startswith("```")), None)
            if end is not None and any("mm-area-banner" in line for line in lines[k:end]):
                at = end + 1
                continue
        return at


def place_info(text, info):
    """The text of a page with info, its dropdown of MSC2020 codes and dependency graph
    (msc/tools/pages.py), under its title, and under the banner of an area; None if the page
    has it."""
    lines, info = text.split("\n"), info.split("\n")
    if info[0] in lines:
        return None
    title = next(i for i, line in enumerate(lines) if line.startswith("# "))
    at = below_banner(lines, title)
    lines[at:at] = ["", *info, ""]
    return "\n".join(lines)


def without_toctree(text):
    """The text of a page without its {toctree}. mystmd reads one as the table of contents of
    the whole site and writes its first level into the page, whatever the {toctree} lists."""
    return TOCTREE.sub("", text)


def main():
    # The titles printed below have maths in Unicode. A redirected stdout on Windows
    # encodes in the code page (cp1252), which lacks those letters; Linux uses UTF-8.
    if sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    src = site_map.read(ROOT / "latex")
    ctx = Context(src)
    entries = [ROOT / layout.myst_rel(s) for s in layout.stems() if not layout.is_intro(s)]
    intros = [ROOT / layout.myst_rel(s) for s in layout.stems() if layout.is_intro(s) and s != layout.FRONT]
    odd = [x for path in entries for x in check_statements(path, ctx) + check_proofs(path, ctx)]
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
        print("The two versions differ (proof labels follow the LaTeX order):", "; ".join(odd))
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
        lines = path.read_text(encoding="utf-8").split("\n")
        if any("mm-area-banner" in line for line in lines):
            continue
        title = next(i for i, line in enumerate(lines) if line.startswith("# "))
        name = site_map.plain(lines[title][2:].strip())   # an alt text shows no formulas
        block = []
        for suffix, theme in (("", "light"), ("-dark", "dark")):
            block += ["", f"```{{image}} ../../images/modernmath/art/areas/{slug}-banner{suffix}.svg",
                      f":alt: The area {name}: its code {code} in MSC2020, beside a network of nodes.",
                      f":class: mm-area-banner mm-area-banner-{theme}", "```"]
        lines[title + 1:title + 1] = block
        path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
        banners += 1
    print(f"Put the banners of {banners} areas under their titles")

    index = MYST / "index.md"
    text = index.read_text(encoding="utf-8")
    if SEARCH_MARK in text:
        text = text.replace(SEARCH_MARK, ":::{anywidget} ./widgets/search-box.mjs\n{}\n:::", 1)
        print("Put the search box on the front page")
    if EXPLORE_MARK in text:
        text = text.replace(EXPLORE_MARK, explore_cards(), 1)
        print("Put the cards of the views of ModernMath on the front page")
    index.write_text(text, encoding="utf-8", newline="\n")

    # The root of the tree of ModernMath is the home page: list its children, the
    # areas of MSC2020 (msc/tools/pages.py writes a page for every node at /msc/).
    text = index.read_text(encoding="utf-8")
    if AREAS in text:
        listed = f":::{{div}}\n:class: mm-areas\n\n{msc_pages.areas_markdown()}\n:::"
        index.write_text(text.replace(AREAS, listed, 1), encoding="utf-8", newline="\n")
        print("Listed the areas of MSC2020, the children of the root, in index.md")

    # Each entry is a node of the tree (rank 4): under its title, a dropdown with its codes
    # and its dependency graph. The theme shows the path from the root to its subject above
    # the title (menu()). The introduction of an area has the same dropdown, for the area,
    # once the area holds an entry: before that it has no graph.
    tree = msc_pages.Tree()
    infos = [(path, msc_pages.entry_info_markdown(tree, layout.stem_of_myst(path))) for path in entries]
    areas = [(path, msc_pages.area_info_markdown(tree, path.parent.name)) for path in intros
             if depgraph.area_has_graph(path.parent.name)]
    placed = []
    for pages in (infos, areas):
        placed.append(0)
        for path, info in pages:
            text = place_info(path.read_text(encoding="utf-8"), info)
            if text is not None:
                path.write_text(text, encoding="utf-8", newline="\n")
                placed[-1] += 1
    print(f"Put the MSC2020 codes and the dependency graph under the titles of {placed[0]} pages "
          f"and {placed[1]} areas")

    listed = 0
    for path in [index] + intros:
        text = path.read_text(encoding="utf-8")
        if (short := without_toctree(text)) != text:
            path.write_text(short, encoding="utf-8", newline="\n")
            listed += 1
    print(f"Left the list of all the areas out of {listed} pages")

    titles = plain_titles([index] + intros + entries)
    if titles:
        print("Wrote the maths in Unicode in the titles:", "; ".join(titles))
    if grouped_toc(tree):
        print("Grouped the pages of each area by sub-area and subject in the table of contents")
    if plain_bibliography():
        print(f"The build reads the bibliography with its maths in Unicode, from {PLAIN_BIBLIOGRAPHY}/")


if __name__ == "__main__":
    main()
