#!/usr/bin/env python3
"""The folders and files of Mathlib on the classes of MSC2020 (msc/mathlib.yaml).

msc/mathlib.yaml gives, for a class of MSC2020 (an area 13-XX, a sub-area 13Axx or a
subject 13A15), the folders and files of Mathlib that are mainly about it, at the commit
of Mathlib pinned in formal/sources.yaml. Each path is listed under the most specific
class that it fits, never repeating that exact path under an ancestor of that class.
Folder links provide navigation: they do not classify every file recursively. A folder
and a more specific descendant can both be useful, as can links from different classes.
Their mathematical suitability is checked by reading the pinned module documentation
against MSC2020; a structural check cannot decide it. The file only points to Mathlib:
it copies none of its code or text.

From it this script writes, into the introduction of every area that it covers, in both
versions, the list "Mathlib in this area": the area's folders and files by sub-area and
subject, each linked to Mathlib's source at the pinned commit and each class to its page
in the tree of ModernMath. The list stands between the lines

    % begin mathlib (msc/tools/mathlib.py)
    % end mathlib

of latex/entries/<area>/00-about.tex and myst/<area>/index.md, after the line
`% formalisation-note`, so that it shows in the dropdown at the foot of the page, where the
links to formalisations belong (AGENTS.md); do not edit it by hand.
The areas of PAGES_ONLY have no such list: their pages link the Mathlib declarations
that formalise their statements, and the map lists only some of Mathlib there.
msc/tools/pages.py shows the paths of every area on the page of each class at /msc/<code>/.

Usage:
    python3 msc/tools/mathlib.py check [CHECKOUT]  # check the file, and that the lists are
                                                   # written; with a checkout of Mathlib at
                                                   # the pinned commit, that Git tracks every
                                                   # path there, with the same spelling
    python3 msc/tools/mathlib.py write             # write the lists into the introductions
    python3 msc/tools/mathlib.py audit [--json]    # report shared paths and directory containment
                                                   # for review, without treating them as errors
"""

import json
import re
import subprocess
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "latex" / "tools"))
import layout  # noqa: E402
import msc  # noqa: E402

MAP = ROOT / "msc" / "mathlib.yaml"
SOURCES = ROOT / "formal" / "sources.yaml"
BEGIN = "% begin mathlib (msc/tools/mathlib.py)"
END = "% end mathlib"
NOTE = "% formalisation-note"
PATH = re.compile(r"Mathlib(/[A-Za-z0-9_.']+)+")
SCOPE = ("Folder links provide navigation to material whose contents may span several MSC "
         "classes; they do not assign every contained file to one class. More specific "
         "descendant links and links from different classes may also be listed.")
# Areas whose classes have Mathlib paths on their pages at /msc/<code>/ but whose
# introductions carry no generated list. Their pages link Mathlib at the level of
# declarations (formal/links/), which the module links of the map do not repeat, and the
# map lists only some of Mathlib there, so a list in the introduction would understate it.
PAGES_ONLY = {"46-XX", "47-XX"}
PARTIAL = ("In this area the map lists only some of Mathlib; the pages of ModernMath "
           "link the Mathlib declarations that formalise their statements.")


def pinned():
    """Mathlib's repository and commit, from formal/sources.yaml."""
    import yaml
    lib = yaml.safe_load(SOURCES.read_text(encoding="utf-8"))["mathlib"]
    return lib["repository"], lib["commit"]


def source_url(path):
    repo, commit = pinned()
    return f"{repo}/{'blob' if path.endswith('.lean') else 'tree'}/{commit}/{path}"


def sort_key(code):
    """The order of MSC2020: an area, then each sub-area followed by its subjects."""
    rank = msc.rank_of(code)
    return (code[:2], "" if rank == 1 else code[2], rank, code)


def read(classes=None):
    """{code: [paths]} in MSC2020 order, with structural checks only."""
    import yaml

    class UniqueKeyLoader(yaml.SafeLoader):
        pass

    def unique_mapping(loader, node, deep=False):
        loader.flatten_mapping(node)
        result = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node, deep=deep)
            if not isinstance(key, str):
                raise yaml.constructor.ConstructorError(
                    None, None, "map keys must be MSC2020 code strings", key_node.start_mark)
            if key in result:
                raise yaml.constructor.ConstructorError(
                    None, None, f"duplicate key {key!r}", key_node.start_mark)
            result[key] = loader.construct_object(value_node, deep=deep)
        return result

    UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)
    classes = msc.read() if classes is None else classes
    try:
        found = yaml.load(MAP.read_text(encoding="utf-8"), Loader=UniqueKeyLoader)
    except yaml.YAMLError as exc:
        raise SystemExit(f"{MAP.name}: invalid YAML: {exc}") from exc
    if found is None:
        found = {}
    if not isinstance(found, dict):
        raise SystemExit(f"{MAP.name}: give a mapping from MSC2020 codes to lists of paths")
    problems = []
    for code, paths in found.items():
        if code not in classes or msc.rank_of(code) not in (1, 2, 3):
            problems.append(f"{code}: not an area, sub-area or subject of MSC2020")
            continue
        if not isinstance(paths, list) or not paths:
            problems.append(f"{code}: give a list of paths")
            continue
        valid = True
        for p in paths:
            if (not isinstance(p, str) or not PATH.fullmatch(p)
                    or any(part in (".", "..") for part in p.split("/"))
                    or any(part.endswith(".lean") for part in p.split("/")[1:-1])):
                problems.append(f"{code}: {p!r} is not a path of Mathlib (Mathlib/...)")
                valid = False
        if valid and len(set(paths)) != len(paths):
            problems.append(f"{code}: a path is listed twice")
    if problems:
        raise SystemExit("\n".join(f"{MAP.name}: {p}" for p in problems))
    for code, paths in found.items():
        ancestor = msc.parent_of(code)
        while ancestor and ancestor != msc.ROOT:
            for p in set(paths) & set(found.get(ancestor) or []):
                problems.append(f"{code}: {p} is also listed under its ancestor {ancestor}; "
                                "keep it at the most specific class")
            ancestor = msc.parent_of(ancestor)
    if problems:
        raise SystemExit("\n".join(f"{MAP.name}: {p}" for p in problems))
    return {code: found[code] for code in sorted(found, key=sort_key)}


def contains_path(directory, path):
    """Strict directory containment, respecting components and .lean file paths."""
    return not directory.endswith(".lean") and path.startswith(directory + "/")


def class_relation(first, second):
    """The MSC relationship from first to second, independent of file containment."""
    if first == second:
        return "same-class"

    def ancestor_of(ancestor, code):
        parent = msc.parent_of(code)
        while parent and parent != msc.ROOT:
            if parent == ancestor:
                return True
            parent = msc.parent_of(parent)
        return False

    if ancestor_of(first, second):
        return "ancestor"
    if ancestor_of(second, first):
        return "descendant"
    return "same-area" if first[:2] == second[:2] else "cross-area"


def overlaps(mapping):
    """Deterministic overlap records for review, not mathematical error reports.

    Each record is a pair of code/path placements. For containment, the first is
    always the containing directory; for a shared path, the codes are in MSC order.
    """
    placements = sorted(((code, path) for code, paths in mapping.items() for path in paths),
                        key=lambda item: (sort_key(item[0]), item[1]))
    out = []
    for (first, path), (second, other) in combinations(placements, 2):
        if path == other:
            kind = "shared-path"
        elif contains_path(path, other):
            kind = "directory-containment"
        elif contains_path(other, path):
            kind = "directory-containment"
            first, path, second, other = second, other, first, path
        else:
            continue
        out.append({"kind": kind, "first_code": first, "first_path": path,
                    "second_code": second, "second_path": other,
                    "msc_relation": class_relation(first, second)})
    return sorted(out, key=lambda row: (sort_key(row["first_code"]), row["first_path"],
                                       sort_key(row["second_code"]), row["second_path"], row["kind"]))


def audit(mapping):
    """A machine-readable inventory of overlaps; suitability still requires review."""
    rows = overlaps(mapping)
    return {"format": 1,
            "placements": sum(len(paths) for paths in mapping.values()),
            "distinct_paths": len({path for paths in mapping.values() for path in paths}),
            "shared_path_pairs": sum(row["kind"] == "shared-path" for row in rows),
            "containment_pairs": sum(row["kind"] == "directory-containment" for row in rows),
            "overlaps": rows}


def by_area(mapping):
    """{area code: [codes]}, each in the order of MSC2020."""
    out = {}
    for code in mapping:
        out.setdefault(f"{code[:2]}-XX", []).append(code)
    return out


def folder_of(area):
    """The folder of an area of ModernMath, or None."""
    return next((slug for slug, _, _ in layout.PARTS if slug[:2] == area[:2]), None)


def outline(area, mapping):
    """[(code, paths, subjects)]: the area itself and its sub-areas, each with the
    subjects under it that have paths: [(code, paths)]."""
    codes = by_area(mapping).get(area, [])
    rows = [(area, mapping.get(area, []), [])] if area in mapping else []
    for sub in sorted({c[:3] + "xx" for c in codes if msc.rank_of(c) > 1}):
        subjects = [(c, mapping[c]) for c in codes if msc.rank_of(c) == 3 and c[:3] == sub[:3]]
        rows.append((sub, mapping.get(sub, []), subjects))
    return rows


INTRO = ("Mathlib, the community library of formalised mathematics for the Lean theorem "
         "prover, treats the subjects of this area in the folders and files below, at the "
         "commit to which the formal links of ModernMath are pinned ({commit}). Each is "
         "listed under the most specific class of MSC2020 that it fits, and links to its "
         "source; each class links to its page in the tree of ModernMath. " + SCOPE)


def tex_text(s):
    return s.replace("\\", "\\textbackslash{}").replace("&", "\\&").replace("_", "\\_").replace("#", "\\#")


MATH = re.compile(r"(\$[^$]*\$|\\\(.*?\\\))")


def tex_title(title):
    """A title of MSC2020 for LaTeX: its maths, $...$ or \\(...\\), kept, the rest escaped,
    and its quotation marks and en dashes in TeX's form again (msc.typographic)."""
    title = "".join(p if MATH.fullmatch(p) else tex_text(p) for p in MATH.split(title))
    return title.replace("“", "``").replace("”", "''").replace("–", "--")


def myst_title(title):
    """A title of MSC2020 for MyST, whose maths is written $...$."""
    return MATH.sub(lambda m: "$" + m.group(0)[2:-2] + "$" if m.group(0).startswith("\\(") else m.group(0), title)


def latex_block(area, mapping, classes):
    repo, commit = pinned()
    def cls(code):
        return (f"\\href{{{layout.SITE}/msc/{code}/}}{{\\textbf{{{code}}}}} "
                f"{tex_title(msc.title(code, classes[code]))}")
    def paths(ps):
        return ", ".join(f"\\href{{{source_url(p)}}}{{\\nolinkurl{{{p}}}}}" for p in ps)
    lines = [BEGIN, "\\textbf{Mathlib in this area.} " + INTRO.format(commit=f"\\href{{{repo}/tree/{commit}}}{{\\texttt{{{commit[:7]}}}}}"), "",
             "{\\sloppy", "\\begin{itemize}"]
    for code, ps, subjects in outline(area, mapping):
        lines.append(f"\\item {cls(code)}" + (f": {paths(ps)}" if ps else ""))
        if subjects:
            lines.append("  \\begin{itemize}")
            lines += [f"  \\item {cls(c)}: {paths(sp)}" for c, sp in subjects]
            lines.append("  \\end{itemize}")
    lines += ["\\end{itemize}", "\\par}", END]
    return "\n".join(lines)


def myst_block(area, mapping, classes):
    repo, commit = pinned()
    def cls(code):
        return f"[**{code}**]({layout.SITE}/msc/{code}/) {myst_title(msc.title(code, classes[code]))}"
    def paths(ps):
        return ", ".join(f"[`{p}`]({source_url(p)})" for p in ps)
    lines = [BEGIN, "", "**Mathlib in this area.** " + INTRO.format(commit=f"[`{commit[:7]}`]({repo}/tree/{commit})"), ""]
    for code, ps, subjects in outline(area, mapping):
        lines.append(f"* {cls(code)}" + (f": {paths(ps)}" if ps else ""))
        lines += [f"  * {cls(c)}: {paths(sp)}" for c, sp in subjects]
    lines.append(END)
    return "\n".join(lines)


BLOCK = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.S)


def targets(mapping, classes):
    """[(file, text it should have)] for the introduction of every area covered, except
    those of PAGES_ONLY, which must not carry the lines of the list."""
    out, problems = [], []
    for area in by_area(mapping):
        slug = folder_of(area)
        if not slug:
            problems.append(f"{area} has Mathlib paths but no folder in latex/tools/layout.py (PARTS)")
            continue
        if area in PAGES_ONLY:
            for rel in (layout.tex_rel(f"{slug}/00-about"), layout.myst_rel(f"{slug}/00-about")):
                text = (ROOT / rel).read_text(encoding="utf-8")
                if BEGIN in text or END in text:
                    problems.append(f"{rel}: {area} is mapped on the class pages only "
                                    f"(PAGES_ONLY); remove the lines {BEGIN!r} and {END!r}")
            continue
        for rel, block in ((layout.tex_rel(f"{slug}/00-about"), latex_block(area, mapping, classes)),
                           (layout.myst_rel(f"{slug}/00-about"), myst_block(area, mapping, classes))):
            path = ROOT / rel
            text = path.read_text(encoding="utf-8")
            if not BLOCK.search(text):
                problems.append(f"{rel}: add the lines {BEGIN!r} and {END!r} where the list goes")
                continue
            if not re.search(rf"\n{NOTE}\n\s*{re.escape(BEGIN)}", text):
                problems.append(f"{rel}: the line {NOTE!r} goes just before {BEGIN!r}")
                continue
            out.append((path, BLOCK.sub(lambda _: block, text)))
    if problems:
        raise SystemExit("\n".join(problems))
    return out


def pinned_tree(checkout, commit):
    """(files, folders) under Mathlib/ that Git tracks at commit in a checkout, or None.

    The paths come from Git, not from the file system, so a path of the map must match a
    tracked file or folder exactly: neither a case-insensitive file system nor an
    untracked file in the checkout can make a broken link pass."""
    run = subprocess.run(["git", "-C", str(checkout), "ls-tree", "-r", "-z", "--name-only",
                          commit, "--", "Mathlib"], capture_output=True, encoding="utf-8")
    if run.returncode:
        return None
    files = {f for f in run.stdout.split("\0") if f}
    folders = {f.rsplit("/", n)[0] for f in files for n in range(1, f.count("/") + 1)}
    return files, folders


def check_checkout(mapping, checkout):
    _, commit = pinned()
    head = subprocess.run(["git", "-C", str(checkout), "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()
    problems = [] if head == commit else [f"{checkout} is at {head or '?'}, not at the pinned commit {commit}"]
    tree = pinned_tree(checkout, commit)
    if tree is None:
        return problems + [f"{checkout}: git cannot list the files of the pinned commit {commit}"]
    files, folders = tree
    for code, paths in mapping.items():
        for p in paths:
            if p not in (files if p.endswith(".lean") else folders):
                kind = "file" if p.endswith(".lean") else "folder"
                problems.append(f"{code}: {p} is not a {kind} of Mathlib at the pinned commit")
    return problems


def main(argv):
    if len(argv) < 2 or argv[1] not in ("check", "write", "audit"):
        print(__doc__)
        return 2
    if ((argv[1] == "audit" and argv[2:] not in ([], ["--json"]))
            or (argv[1] == "write" and len(argv) != 2)
            or (argv[1] == "check" and len(argv) > 3)):
        print(__doc__)
        return 2
    classes = msc.read()
    mapping = read(classes)
    if argv[1] == "audit":
        report = audit(mapping)
        if "--json" in argv[2:]:
            print(json.dumps(report, indent=2))
        else:
            print(f"{MAP.name}: {report['placements']} placements, {report['distinct_paths']} distinct paths; "
                  f"{report['shared_path_pairs']} shared-path pairs, "
                  f"{report['containment_pairs']} directory-containment pairs")
            print("These overlaps require mathematical review; they are not validation failures.")
            for row in report["overlaps"]:
                print(f"{row['kind']} ({row['msc_relation']}): "
                      f"{row['first_code']} {row['first_path']} -> "
                      f"{row['second_code']} {row['second_path']}")
        return 0
    files = targets(mapping, classes)
    if argv[1] == "write":
        changed = 0
        for path, text in files:
            if path.read_text(encoding="utf-8") != text:
                path.write_text(text, encoding="utf-8", newline="\n")
                changed += 1
        print(f"Wrote the lists of Mathlib into {changed} of {len(files)} introductions")
        return 0
    problems = [f"{path.relative_to(ROOT).as_posix()}: the list of Mathlib is out of date; "
                "run python3 msc/tools/mathlib.py write"
                for path, text in files if path.read_text(encoding="utf-8") != text]
    if len(argv) > 2:
        problems += check_checkout(mapping, argv[2])
    if problems:
        print("\n".join(problems))
        return 1
    n = sum(len(p) for p in mapping.values())
    distinct = len({p for paths in mapping.values() for p in paths})
    print(f"{MAP.name}: {n} placements of {distinct} distinct Mathlib paths under {len(mapping)} classes of MSC2020 in "
          f"{len(by_area(mapping))} areas" + (", all in the checkout" if len(argv) > 2 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
