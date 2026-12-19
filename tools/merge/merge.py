#!/usr/bin/env python3
"""Build the parts of ModernMath from the five wikis (see MERGE-PLAN.md).

Usage: python3 tools/merge/merge.py SOURCES

SOURCES holds one folder per part, named after the part (topological-dynamics,
borel-complexity, ...), each a copy of the main branch of the wiki's repository.
The script writes, in this repository:

  latex/entries/<part>/...     the entries, with part.tex (\\part, strands, \\input lines)
  myst/<part>/...              their MyST twins, the wiki's front page as index.md
  latex/tags                   the permanent tags (topological dynamics unchanged, the
                               other parts reassigned in their blocks)
  legacy/<part>.tsv            old tag, new tag, old label, new label
  references/*.bib             the bibliography, split into shared and per-part files
  figures/, myst/widgets/      figures and widgets of all parts

and stubs for the front matter (latex/entries/00-modernmath.tex, myst/index.md) that
W5 rewrites. It was run once, after the freeze (28 November 2026). Do not run it again:
it would overwrite the parts, and with them the reviews merged since.
"""

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "latex" / "tools"))
import layout  # noqa: E402

SOURCES = Path(sys.argv[1]).resolve()
CODES = {"topological-dynamics": "td", "borel-complexity": "bc", "polish-groups": "pg",
         "ordered-algebra": "oa", "c-star-algebras": "cs"}
REPOS = {"topological-dynamics": "topdyn-encyclopaedia",
         "borel-complexity": "borelcomplexity-encyclopaedia",
         "polish-groups": "polishgroups-encyclopaedia",
         "ordered-algebra": "orderedalgebra-encyclopaedia",
         "c-star-algebras": "cstaralgebras-encyclopaedia"}
# Labels used in two wikis: renamed in one part (MERGE-PLAN.md, "Labels that two wikis share").
SHARED_WITH_PG = ["def:g-space", "def:polish-group", "ex:polish-groups", "prop:orbit-er-analytic",
                  "sec:actions", "sec:polish-groups", "thm:automatic-continuity",
                  "thm:birkhoff-kakutani", "thm:effros", "thm:logic-action-universal", "thm:miller",
                  "thm:non-archimedean", "thm:pettis", "thm:universal-g-space"]
RENAMES = {
    "topological-dynamics": {},
    "borel-complexity": {**{l: f"{l}-bc" for l in SHARED_WITH_PG}, "sec:about": "sec:about-bc"},
    "polish-groups": {"sec:about": "sec:about-pg"},
    "ordered-algebra": {"sec:about": "sec:about-oa"},
    "c-star-algebras": {"sec:about": "sec:about-cs", "thm:quotients": "thm:quotients-cs",
                        "fig:bratteli": "fig:bratteli-cs"},
}
FIGURE_RENAMES = {"c-star-algebras": {"bratteli": "bratteli-cs"}}
TOKEN = r"(?<![\w:.\-]){}(?![\w:.\-])"


def myst_label(label):
    return label.replace(":", "-", 1)


def rename(text, part, myst):
    for old, new in RENAMES[part].items():
        if myst:
            old, new = myst_label(old), myst_label(new)
        text = re.sub(TOKEN.format(re.escape(old)), new, text)
    for old, new in FIGURE_RENAMES.get(part, {}).items():
        text = re.sub(rf"(?<![\w-]){re.escape(old)}(?=\.svg|\}})", new, text)
    return text


def read_strands(src):
    """The strands of a wiki's map, from its latex/tools/site_map.py."""
    text = (src / "latex/tools/site_map.py").read_text(encoding="utf-8")
    block = re.search(r"^STRANDS = \[(.*?)^\]", text, re.S | re.M).group(1)
    return re.findall(r'\("([^"]+)",\s*"([^"]+)"\)', block)


def to_tag(n):
    s = ""
    for _ in range(4):
        n, r = divmod(n, 36)
        s = layout_alphabet[r] + s
    return s


layout_alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def read_tags(src):
    pairs = []
    for line in (src / "latex/tags").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            tag, label = line.split()
            pairs.append((tag, label))
    return pairs


def bib_entries(text):
    """(key, entry text) for each entry of a .bib file."""
    out = []
    for chunk in re.split(r"(?m)^(?=@)", text):
        m = re.match(r"@\w+\s*\{\s*([^,\s]+)\s*,", chunk)
        if m:
            out.append((m.group(1), chunk.strip() + "\n"))
    return out


def clean():
    for path in [ROOT / "latex/entries", ROOT / "references", ROOT / "legacy"]:
        shutil.rmtree(path, ignore_errors=True)
    for slug, _, _ in layout.PARTS:
        shutil.rmtree(ROOT / "myst" / slug, ignore_errors=True)
    shutil.rmtree(ROOT / "myst/entries", ignore_errors=True)
    for path in [ROOT / "latex/main.tex", ROOT / "references.bib"]:
        path.unlink(missing_ok=True)
    for svg in (ROOT / "figures").glob("*"):
        svg.unlink()


def main():
    clean()
    (ROOT / "latex/entries").mkdir(parents=True)
    (ROOT / "references").mkdir()
    (ROOT / "legacy").mkdir()
    tag_lines = ["# Permanent tags: TAG LABEL. Append-only; never edit or delete lines.",
                 "# The first character of a tag is the block of its part (latex/tools/layout.py)."]
    bib = {}  # key -> {"text":..., "parts": [...]}
    part_inputs = []
    widgets_done = set()
    for slug, title, block in layout.PARTS:
        src = SOURCES / slug
        if not src.exists():
            continue
        part_inputs.append(slug)
        main_tex = (src / "latex/main.tex").read_text(encoding="utf-8")
        stems = re.findall(r"\\input\{entries/([^}]+)\}", main_tex)
        out_tex = ROOT / "latex/entries" / slug
        out_md = ROOT / "myst" / slug
        out_tex.mkdir(parents=True)
        out_md.mkdir(parents=True)

        # Entries, LaTeX and MyST.
        for stem in stems:
            tex = (src / "latex/entries" / f"{stem}.tex").read_text(encoding="utf-8")
            if stem == "00-about":
                tex = tex.replace("\\section{About this encyclopaedia}", "\\section{About this part}", 1)
            (out_tex / f"{stem}.tex").write_text(rename(tex, slug, myst=False),
                                                 encoding="utf-8", newline="\n")
            md = src / "myst/entries" / f"{stem}.md"
            if stem == "00-about":
                text = (src / "myst/index.md").read_text(encoding="utf-8")
                text = intro_page(text)
                (out_md / "index.md").write_text(rename(text, slug, myst=True),
                                                 encoding="utf-8", newline="\n")
            elif md.exists():
                (out_md / f"{stem}.md").write_text(rename(md.read_text(encoding="utf-8"), slug, myst=True),
                                                   encoding="utf-8", newline="\n")
        strands = read_strands(src)
        lines = [f"% {title}: a part of ModernMath (see latex/tools/layout.py).",
                 f"% Former wiki: https://github.com/eulogica/{REPOS[slug]}",
                 f"\\part{{{title}}}\\label{{part:{slug}}}",
                 "% The strands of the map of the encyclopaedia: first entry, title.",
                 *[f"% strand: {stem} {t if not t.startswith('Proofs') else f'Proofs ({title})'}"
                   for stem, t in strands],
                 "",
                 *[f"\\input{{entries/{slug}/{stem}}}" for stem in stems]]
        (out_tex / "part.tex").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

        # Tags.
        old_pairs = read_tags(src)
        legacy = ["# old tag\tnew tag\told label\tnew label"]
        n = block * 36 ** 3
        for old_tag, old_label in old_pairs:
            new_label = RENAMES[slug].get(old_label, old_label)
            if block == 0:
                new_tag = old_tag
            else:
                new_tag = to_tag(n)
                n += 1
            tag_lines.append(f"{new_tag} {new_label}")
            legacy.append(f"{old_tag}\t{new_tag}\t{old_label}\t{new_label}")
        (ROOT / "legacy" / f"{slug}.tsv").write_text("\n".join(legacy) + "\n",
                                                     encoding="utf-8", newline="\n")

        # Bibliography.
        for key, text in bib_entries((src / "references.bib").read_text(encoding="utf-8")):
            entry = bib.setdefault(key, {"text": text, "parts": []})
            if len(text) > len(entry["text"]):
                entry["text"] = text  # keep the fuller record
            entry["parts"].append(slug)

        # Figures and their script.
        for svg in sorted((src / "figures").glob("*.svg")):
            name = FIGURE_RENAMES.get(slug, {}).get(svg.stem, svg.stem)
            target = ROOT / "figures" / f"{name}.svg"
            assert not target.exists(), f"figure {name}.svg in two parts"
            shutil.copy(svg, target)
        script = (src / "figures/make_figures.py").read_text(encoding="utf-8")
        for old, new in FIGURE_RENAMES.get(slug, {}).items():
            script = script.replace(f'"{old}.svg"', f'"{new}.svg"').replace(f"'{old}.svg'", f"'{new}.svg'")
        (ROOT / "figures" / f"make_{slug.replace('-', '_')}.py").write_text(script, encoding="utf-8",
                                                                            newline="\n")

        # Widgets: the same two in every wiki, plus the topological dynamics illustrations.
        for w in sorted((src / "myst/widgets").glob("*")):
            if w.name not in widgets_done:
                shutil.copy(w, ROOT / "myst/widgets" / w.name)
                widgets_done.add(w.name)

    (ROOT / "latex/tags").write_text("\n".join(tag_lines) + "\n", encoding="utf-8", newline="\n")

    shared = {k: v for k, v in bib.items() if len(set(v["parts"])) > 1}
    (ROOT / "references/shared.bib").write_text(
        "% Works cited in more than one part of ModernMath.\n\n"
        + "\n".join(v["text"] for k, v in sorted(shared.items())), encoding="utf-8", newline="\n")
    for slug in part_inputs:
        own = {k: v for k, v in bib.items() if k not in shared and v["parts"][0] == slug}
        (ROOT / "references" / f"{slug}.bib").write_text(
            f"% Works cited in the part {layout.PART_TITLE[slug]} of ModernMath.\n\n"
            + "\n".join(v["text"] for k, v in own.items()), encoding="utf-8", newline="\n")

    write_main(part_inputs)
    write_front_matter(part_inputs)
    write_myst_config(part_inputs)
    print(f"Merged {len(part_inputs)} parts; {len(tag_lines) - 2} tags; {len(bib)} works "
          f"({len(shared)} shared).")


def intro_page(text):
    """A wiki's front page, as the introduction of its part: without the map, which is
    drawn on the ModernMath front page, and with paths one folder deeper."""
    text = text.replace("% map-of-the-encyclopaedia\n\n", "").replace("% map-of-the-encyclopaedia\n", "")
    text = re.sub(r"\]\(\.\./", "](../../", text)
    text = re.sub(r"(\{image\}|\{figure\}|\{anywidget\}) \.\./", r"\1 ../../", text)
    text = re.sub(r"(\{anywidget\}) \./widgets/", r"\1 ../widgets/", text)
    # The Sphinx table of contents of the part: its entries, by file name.
    text = re.sub(r"```\{toctree\}.*?```", "```{toctree}\n:maxdepth: 1\n:glob:\n\n[0-9]*\n```",
                  text, flags=re.S)
    return text


def write_main(parts):
    old = (SOURCES / "topological-dynamics/latex/main.tex").read_text(encoding="utf-8")
    preamble = old[old.index("\\documentclass"):old.index("\\title{")]
    bibs = ",".join(["references/shared"] + [f"references/{p}" for p in parts])
    text = f"""% ModernMath: a living, hypertextual encyclopaedia of modern mathematics.
% Main file for both outputs:
%   * web: plasTeX + plastexdepgraph  (see build.sh)
%   * PDF: pdflatex + bibtex
% Each part is latex/entries/<part>/part.tex; the parts are listed in
% latex/tools/layout.py. Conventions for authors (human or AI) are in ../AGENTS.md.
{preamble}\\title{{ModernMath}}
\\author{{A living, hypertextual encyclopaedia of modern mathematics. Editor:
  \\href{{https://logicartificialis.org}}{{LogicArtificialis}}\\\\[2ex]
  \\includegraphics[width=4cm,alt={{The LogicArtificialis monogram: navy LA initials
  with a gold turnstile, above the wordmark LogicArtificialis.}}]{{monogram}}}}
\\date{{}}

\\begin{{document}}
\\maketitle
\\tableofcontents

\\input{{entries/00-modernmath}}
""" + "".join(f"\\input{{entries/{p}/part}}\n" for p in parts) + f"""
\\bibliographystyle{{plain}}
\\bibliography{{{bibs}}}
\\end{{document}}
"""
    (ROOT / "latex" / layout.MAIN).write_text(text, encoding="utf-8", newline="\n")


def write_front_matter(parts):
    items = "\n".join(f"\\item \\hyperref[{'sec:about' if p == 'topological-dynamics' else 'sec:about-' + CODES[p]}]"
                      f"{{{layout.PART_TITLE[p]}}}" for p in parts)
    (ROOT / "latex/entries/00-modernmath.tex").write_text(f"""% The front matter of ModernMath (twin of myst/index.md). A stub, to be written by W5.
\\section{{About ModernMath}}\\label{{sec:modernmath}}

ModernMath is a living, hypertextual encyclopaedia of modern mathematics, edited by
\\href{{https://logicartificialis.org}}{{LogicArtificialis}}. It is meant to grow: entries
are added and revised over time. Its parts are:
\\begin{{itemize}}
{items}
\\end{{itemize}}
""", encoding="utf-8", newline="\n")
    links = "\n".join(f"- [{layout.PART_TITLE[p]}](#{'sec-about' if p == 'topological-dynamics' else 'sec-about-' + CODES[p]})"
                      for p in parts)
    (ROOT / "myst/index.md").write_text(f"""(sec-modernmath)=
# ModernMath

*A living, hypertextual encyclopaedia of modern mathematics. Editor:
[LogicArtificialis](https://logicartificialis.org).*

ModernMath is meant to grow: entries are added and revised over time. Hover over a
reference to a definition or theorem to preview it. Its parts are:

{links}

% map-of-the-encyclopaedia

```{{toctree}}
:maxdepth: 1
:glob:

*/index
bibliography
```
""", encoding="utf-8", newline="\n")


def write_myst_config(parts):
    path = ROOT / "myst/myst.yml"
    text = path.read_text(encoding="utf-8")
    toc = ["  toc:", "    - file: index.md"]
    for p in parts:
        toc += [f"    - file: {p}/index.md", "      children:", f"        - pattern: {p}/[0-9]*.md"]
    text = re.sub(r"^  toc:\n(?:    .*\n)+", "\n".join(toc) + "\n", text, flags=re.M)
    text = re.sub(r"^  title: .*$", "  title: ModernMath", text, flags=re.M)
    text = re.sub(r"^  subtitle: .*$", f"  subtitle: {layout.SUBTITLE}", text, flags=re.M)
    bibs = "\n".join(f"    - ../references/{n}.bib" for n in ["shared", *parts])
    text = re.sub(r"^  bibliography:\n(?:    - .*\n)+", f"  bibliography:\n{bibs}\n", text, flags=re.M)
    text = re.sub(r"^    logo_text: .*$", "    logo_text: ModernMath", text, flags=re.M)
    if "folders: true" not in text:
        text = text.replace("  options:\n", "  options:\n    # Each part is a folder: modernmath.com/<part>/<entry>.\n    folders: true\n", 1)
    path.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
