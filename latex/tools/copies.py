#!/usr/bin/env python3
"""Copies of ModernMath for programs: each page as Markdown, and the data of all statements.

Writes into SITE:

  * <area>/<page>.md, beside the page <area>/<page>/ of the MyST site: the page as plain
    Markdown with its maths in TeX; also <area>.md, the introduction of an area, and
    guide.md. They are made from the MyST files. What only a MyST builder understands is
    written out: each statement opens with its number, name, tag and flag and ends with its
    sources (statement_sources.py), references are links to the statement they name,
    citations are keys, with the works at the end.
    These addresses are as permanent as those of the pages;
  * data/statements.json: every statement of the encyclopaedia, with its tag, its text and
    what it uses. The guide describes it ("Copies for programs", myst/guide.md): a change
    of its form needs a new number in FORMAT and a change of the guide.

Each MyST page links to both, in its head (myst/tools/head_tags.py) and at its foot
(myst/tools/source_links.py). Run once the MyST site is in SITE: the numbers of the
equations are read from its pages.

Usage:
  python3 latex/tools/copies.py SITE
"""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dates  # noqa: E402
import layout  # noqa: E402
import page_tags  # noqa: E402
import search  # noqa: E402
import site_map  # noqa: E402
import statement_sources  # noqa: E402
import status  # noqa: E402

FORMAT = 2  # 1 until 23 December 2026: the numbers of pages were integers
GUIDE = "guide"
DATA = "data/statements.json"
FLAG = {"certified": "certified by a proof assistant", "published": "published",
        "preprint": "only in preprints"}
# The lines before what ends an entry, on the site in dropdowns at the foot of the page.
ENDS = {"% history": "History", "% formalisation-note": "Formalisation"}
CITED = ("author", "editor", "title", "journal", "booktitle", "publisher", "volume", "number",
         "year", "pages", "doi", "eprint", "url")

OPEN = re.compile(r"(:{3,}|`{3,})\{([\w:-]+)\}[ \t]*(.*)")
OPTION = re.compile(r":([\w-]+):[ \t]*(.*)")
TARGET = re.compile(r"\(((?:sec|fig|tab|eq)[\w:-]*)\)=\s*")
HEADING = re.compile(r"^\(([\w:-]+)\)=\s*\n(#+)[ \t]+(.*?)[ \t]*$", re.M)
TABLE = re.compile(r"^:{3,}\{table\}.*\n:name:[ \t]*([\w:-]+)", re.M)
EQUATION = re.compile(r"\$\$[ \t]*\(([\w:-]+)\)[ \t]*$", re.M)
ROLE = re.compile(r"\{([\w:]+)\}`([^`]*)`")
LINK = re.compile(r"\[([^\[\]]*)\]\(#([\w:-]+)\)")
FILE = re.compile(r"\[([^\[\]]*)\]\(((?:\.\./)*[\w./-]*?[\w-]+)\.md(#[\w:-]+)?\)")
NUMBER = re.compile(r"\(<!-- -->([^<]*)<!-- -->\)")


def address(stem, label=None):
    """The page of an entry on the MyST site, or the place of a label on it."""
    return f"{layout.SITE}/{layout.myst_slug(stem)}" + (f"#{layout.myst_id(label)}" if label else "")


def works():
    """The works of the bibliography, by key: their fields as plain text."""
    found = {}
    for path in layout.bibliographies():
        text = path.read_text(encoding="utf-8")
        for m in status.ENTRY.finditer(text):
            body, _ = site_map.balanced(text, text.index("{", m.start()))
            fields = {"type": m.group(1).lower()}
            for f in re.finditer(r"(?:\A[^,]*)?,\s*(\w+)\s*=\s*(?=([{\"]|\w+))", body):
                if f.group(2) == "{":
                    value, _ = site_map.balanced(body, f.end())
                elif f.group(2) == '"':
                    value = body[f.end() + 1:body.index('"', f.end() + 1)]
                else:
                    value = f.group(2)
                fields.setdefault(f.group(1).lower(), " ".join(value.split()))
            found.setdefault(m.group(2), fields)
    return found


def names(people):
    """"Becker, Howard and Kechris, Alexander S." as "Howard Becker and Alexander S. Kechris"."""
    return layout.series(" ".join(reversed([x.strip() for x in p.split(",", 1)]))
                         for p in people.split(" and "))


def work(fields):
    """A work, as a line of Markdown."""
    f = {k: v if k in ("doi", "eprint", "url") else site_map.plain(v).replace("*", "\\*")
         for k, v in fields.items() if k in CITED}
    who = names(site_map.plain(fields.get("author") or fields.get("editor") or ""))
    where = f.get("journal") or f.get("booktitle") or f.get("publisher") or ""
    if f.get("journal") and f.get("volume"):
        where += f" {f['volume']}" + (f"({f['number']})" if f.get("number") else "")
    link = (f"https://doi.org/{f['doi']}" if f.get("doi") else
            f"https://arxiv.org/abs/{f['eprint']}" if f.get("eprint") else f.get("url"))
    parts = [who, f"*{f.get('title', '')}*", where, f.get("year"),
             "pp. " + f["pages"] if f.get("pages") and where else None, link]
    return ", ".join(p for p in parts if p)


class Copies:
    """The entries as Markdown. equations gives the numbers of the labelled equations of an
    entry, by its stem."""

    def __init__(self, src, flags, tags, changed, equations):
        self.src, self.flags, self.tags, self.changed = src, flags, tags, changed
        self.equations, self.works = equations, works()
        self.statement = {layout.myst_id(s["label"]): s for s in src["statements"]}
        self.sources = {s["label"]: statement_sources.rows(s["text"]) for s in src["statements"]}
        self.place = {}   # id of a section or a table -> (its title, its address)
        for stem in layout.stems():
            text = (layout.ROOT / layout.myst_rel(stem)).read_text(encoding="utf-8")
            for label, level, title in HEADING.findall(text):
                # The page has no anchor for its own title.
                self.place[layout.myst_id(label)] = (title, address(stem, label if len(level) > 1 else None))
            for n, label in enumerate(TABLE.findall(text), 1):
                self.place[layout.myst_id(label)] = (f"Table {n}", address(stem, label))
        self.figure = {layout.myst_id(f["label"]): f for f in src["figures"] if f["label"]}
        self.texts = {}   # label of a statement -> its text
        self.tag_of_page = {stem: tag for stem, (_, tag) in page_tags.by_stem().items()}
        self.unknown = []

    # -------------------------------------------------------------- inline text
    def target(self, label, stem):
        """What a label names, and its address."""
        key = layout.myst_id(label)
        if key in self.statement:
            s = self.statement[key]
            return f"{s['kind'].capitalize()} {s['num']}", address(s["file"], s["label"])
        if key in self.place:
            return self.place[key]
        if key in self.figure:
            f = self.figure[key]
            return f"Figure {f['num']}", address(f["file"], f["label"])
        self.unknown.append(f"{stem}: {label}")
        return label, f"{address(stem)}#{key}"

    def inline(self, text, stem, cited):
        """Text with its references, citations and links to files written out."""
        def role(m):
            kind, arg = m.group(1), m.group(2).strip()
            if kind.startswith("cite"):
                keys = [k.strip() for k in arg.split(",")]
                cited.update(dict.fromkeys(keys))
                return "[" + ", ".join(keys) + "]"
            if kind == "eq":
                key = layout.myst_id(arg)
                local = self.equations.get(stem, {})
                if key in local:
                    return f"({local[key]})"
                # An entry split can turn a local equation reference into a
                # cross-entry one. Equation numbers are page-local: link the
                # number to its owning entry, rather than emitting a raw label.
                matches = [(owner, numbers[key]) for owner, numbers in self.equations.items()
                           if key in numbers]
                if len(matches) == 1:
                    owner, number = matches[0]
                    return f"[({number})]({address(owner, key)})"
                return f"({arg})"
            named = re.fullmatch(r"(.*?)\s*<([^<>]+)>", arg, re.S)
            name, to = self.target(named.group(2) if named else arg, stem)
            return f"[{named.group(1) if named else name}]({to})"

        def link(m):
            name, to = self.target(m.group(2), stem)
            return f"[{m.group(1) or name}]({to})"

        def page(m):
            path = (layout.ROOT / layout.myst_rel(stem) if stem != GUIDE else
                    layout.MYST / "guide.md").parent / f"{m.group(2)}.md"
            slug = GUIDE + "/" if path.resolve() == layout.MYST / "guide.md" else \
                layout.myst_slug(layout.stem_of_myst(path))
            return f"[{m.group(1)}]({layout.SITE}/{slug}{(m.group(3) or '').lower()})"

        return FILE.sub(page, LINK.sub(link, ROLE.sub(role, text)))

    # -------------------------------------------------------------- blocks
    def head_of(self, label, title):
        """The opening words of a statement: its number, name, tag and flag."""
        s = self.statement[layout.myst_id(label)]
        tag, flag = self.tags.get(s["label"]), FLAG.get(self.flags.get(s["label"]))
        notes = [f"[tag {tag}]({layout.SITE}/latex/tag/{tag}.html)"] * bool(tag) + [flag] * bool(flag)
        return (f"**{s['kind'].capitalize()} {s['num']}**" + (f" ({title})" if title else "") + "."
                + (f" *{', '.join(notes)}*" if notes else ""))

    def block(self, name, title, options, body, stem, cited):
        """A directive, written out; body is already Markdown."""
        kind = name.removeprefix("prf:")
        if kind == "proof":
            return f"*{title or 'Proof'}.* {body.strip()} ∎"
        if name.startswith("prf:"):
            label = options.get("label", "")
            if layout.myst_id(label) not in self.statement:
                return f"**{kind.capitalize()}**{f' ({title})' if title else ''}.\n\n{body.strip()}"
            self.texts[self.statement[layout.myst_id(label)]["label"]] = self.inline(body.strip(), stem, {})
            literature = self.sources[self.statement[layout.myst_id(label)]["label"]]
            for _, row in literature:
                cited.update((p[1], None) for p in row if p[0] == "cite")
            return "\n\n".join([self.head_of(label, title), body.strip()] + [
                f"*{what}:* {statement_sources.markdown(row)}" for what, row in literature])
        if name == "figure":
            number, to = self.target(options.get("name", ""), stem)
            alt = " ".join(options.get("alt", "").split())
            return f"**[{number}]({to})**. {body.strip()}" + (f"\n\n*What it shows:* {alt}" if alt else "")
        if name in ("table", "list-table"):
            return "\n\n".join(x for x in (title, body.strip()) if x)
        if name == "toctree":   # the entries of an area
            part = layout.part_of(stem)
            return "\n".join(f"- [{site_map.plain(e['title'])}]({layout.SITE}/{layout.markdown_rel(e['file'])})"
                             for e in self.src["entries"] if layout.part_of(e["file"]) == part
                             and not layout.is_intro(e["file"]))
        return ""   # images

    def blocks(self, lines, stem, cited, until=None):
        """The Markdown of the lines up to the fence that closes the block; takes them from
        the front of the list."""
        out = []
        while lines:
            line = lines.pop(0)
            if until and line.strip() == until:
                break
            opening = OPEN.fullmatch(line.strip())
            if opening:
                fence, name, title = opening.groups()
                options, last = {}, None
                while lines and (OPTION.fullmatch(lines[0]) or last and lines[0].startswith("  ")):
                    m = OPTION.fullmatch(lines[0])
                    if m:
                        last = m.group(1)
                        options[last] = m.group(2)
                    else:
                        options[last] += " " + lines[0].strip()
                    lines.pop(0)
                body = self.blocks(lines, stem, cited, fence)
                written = self.block(name, self.inline(title, stem, cited), options, body, stem, cited)
                if written:
                    out += ["", written, ""]
            elif line in ENDS:
                out += ["", f"## {ENDS[line]}", ""]
            elif not TARGET.fullmatch(line) and not line.startswith("%"):
                out.append(line)
        text = "\n".join(out)
        if until is None:
            text = self.inline(text, stem, cited)
        return text

    def entry(self, stem, path=None):
        """An entry, the introduction of an area or the guide, as Markdown."""
        path = path or layout.ROOT / layout.myst_rel(stem)
        text = dates.FRONT_MATTER.sub("", path.read_text(encoding="utf-8"))
        number = self.equations.get(stem, {})
        text = EQUATION.sub(lambda m: f"\\tag{{{number[layout.myst_id(m.group(1))]}}} $$"
                            if layout.myst_id(m.group(1)) in number else "$$", text)
        cited = {}
        text = self.blocks(text.split("\n"), stem, cited)
        title, _, text = text.strip().partition("\n")
        slug = layout.myst_slug(stem) if stem != GUIDE else GUIDE + "/"
        label = next((e["page"] for e in self.src["entries"] if e["file"] == stem), None)
        about = [f"Page{f' {label}' if label else ''}: <{layout.SITE}/{slug}>"]
        tag = self.tag_of_page.get(stem)
        if tag:
            about.append(f"Tag, to cite it by: [{tag}]({layout.SITE}{page_tags.address(tag)})")
        area = layout.PART_TITLE.get(layout.part_of(stem) or "")
        if area and not layout.is_intro(stem):
            about.append(f"Area: [{area}]({address(layout.part_of(stem) + '/00-about')})")
        day = self.changed.get(path.relative_to(layout.ROOT).as_posix())
        if day:
            about.append(f"Last changed: {day}")
        about.append(f"Licence: [{layout.LICENCE}]({layout.LICENCE_URL}), credit to ModernMath, "
                     "edited by LogicArtificialis")
        about.append(f"From [ModernMath]({layout.SITE}/); [how to read it]({layout.SITE}/{GUIDE}/)")
        out = [title, "", *(f"- {x}" for x in about), "", text.strip()]
        known = [k for k in cited if k in self.works]
        if known:
            out += ["", "## Works cited", "", *(f"- [{k}] {work(self.works[k])}" for k in sorted(known))]
        return re.sub(r"\n{3,}", "\n\n", "\n".join(out)) + "\n"

    # -------------------------------------------------------------- data
    def data(self):
        """The content of data/statements.json; entry() must have seen every entry."""
        mains = search.main_results(self.src)
        page_tag = self.tag_of_page
        entries = [dict(id=e["file"], number=e["page"], tag=page_tag[e["file"]],
                        tag_url=layout.SITE + page_tags.address(page_tag[e["file"]]),
                        title=site_map.plain(e["title"]),
                        area=layout.part_of(e["file"])[:2] + "-XX", url=address(e["file"]),
                        markdown=f"{layout.SITE}/{layout.markdown_rel(e['file'])}",
                        modified=self.changed.get(layout.myst_rel(e["file"])))
                   for e in self.src["entries"] if e["file"] != layout.FRONT]
        statements = []
        for s in self.src["statements"]:
            deps = self.src["deps"].get(s["label"], {"statement": [], "proof": []})
            tag = self.tags.get(s["label"])
            statements.append(dict(
                label=s["label"], tag=tag, kind=s["kind"], number=s["num"],
                name=site_map.plain(s["title"]) or None, entry=s["file"],
                url=address(s["file"], s["label"]),
                tag_url=f"{layout.SITE}/latex/tag/{tag}.html" if tag else None,
                flag=self.flags.get(s["label"]), main=s["label"] in mains,
                uses=deps["statement"], proof_uses=deps["proof"], cites=s["cites"],
                sources={what: statement_sources.markdown(row) for what, row in self.sources[s["label"]]} or None,
                text=self.texts.get(s["label"])))
        return dict(format=FORMAT, about=f"{layout.SITE}/{GUIDE}/#sec-copies-for-programs",
                    licence=layout.LICENCE_URL, credit="ModernMath, edited by LogicArtificialis",
                    commit=search.git_commit(), entries=entries, statements=statements)


def equations(site, stems):
    """The numbers of the labelled equations of each entry, read from its built page."""
    found = {}
    for stem in stems:
        page = Path(site) / layout.myst_slug(stem) / "index.html"
        labels = EQUATION.findall((layout.ROOT / layout.myst_rel(stem)).read_text(encoding="utf-8"))
        if not labels or not page.is_file():
            continue
        text = page.read_text(encoding="utf-8")
        for label in labels:
            key = layout.myst_id(label)
            at = text.find(f'id="{html.escape(key)}"')
            m = NUMBER.search(text, at) if at >= 0 else None
            if m:
                found.setdefault(stem, {})[key] = m.group(1)
            else:
                print(f"{stem}: the equation {label} has no number on its page")
    return found


def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    site = Path(sys.argv[1])
    src = site_map.read(layout.LATEX)
    stems = [s for s in layout.stems() if s != layout.FRONT]
    copies = Copies(src, status.classify(src), search.read_tags(), dates.modified(), equations(site, stems))
    size = 0
    for stem in [*stems, GUIDE]:
        path, rel = None, f"{GUIDE}.md"
        if stem == GUIDE:
            path = layout.MYST / rel
        else:
            rel = layout.markdown_rel(stem)
        target = site / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        size += target.write_text(copies.entry(stem, path), encoding="utf-8", newline="\n")
    if copies.unknown:
        sys.exit("References to nothing: " + "; ".join(copies.unknown[:20]))
    data = copies.data()
    silent = [s["label"] for s in data["statements"] if not s["text"]]
    if silent:
        sys.exit("Statements without a text in the MyST files: " + ", ".join(silent[:20]))
    target = site / DATA
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8", newline="\n")
    print(f"Wrote {len(stems) + 1} Markdown copies ({size / 1e6:.1f} million characters) and "
          f"{len(data['statements'])} statements ({target.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
