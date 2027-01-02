"""Check formal/: every link names a statement of the encyclopaedia, a known source,
an allowed match and a check date, and every linked declaration was located at the
pinned commit (formal/data/), or, for ModernMath's own code, exists in formal/lean; and
every record of formal/upstream.yaml names a file or declaration of formal/lean, a stage,
and a link where the stage needs one; and ModernMath holds no copy of another library's
code (copy_problems); and no note shows raw TeX to readers (raw_tex); and the files of
formal/lean/ModernMath keep the rules of lean_guards.py on options, metaprogramming and
imports, and its Lake project has the pins of formal/sources.yaml (pin_problems); and the
data of the Lean extraction are in the form that lean_data.py writes, with the short lists
of dependencies (lean_data.problems); and the clauses that native-coverage.json gives to
ModernMath's own statements, and the records of reviews.yaml, are complete and agree with
the tags and the pages (correspondence.problems). Run by the build workflow.

    python3 formal/tools/check.py
"""
import json
import re
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import correspondence  # noqa: E402
import formal  # noqa: E402
import lean_data  # noqa: E402
import lean_guards  # noqa: E402
import ledger  # noqa: E402

sys.path.insert(0, str(formal.ROOT / "latex" / "tools"))
import layout  # noqa: E402


# What formal/data/ may say of a declaration of another library: where it is, for the
# links to it, and what Lean says of it. Its code, docstring, signature and file notice
# stay in the library, which the sites link to (formal/README.md).
COPIED = {"code", "statement", "doc", "signature", "copyright", "authors"}


def copy_problems(data):
    """Copies of the code of Mathlib, Tau Ceti or another library in formal/."""
    out = []
    for src, d in data.items():
        found = sorted({k for info in d["declarations"].values() for k in info} & COPIED)
        if found:
            out.append(f"formal/data has the {', '.join(found)} of {src} declarations: ModernMath "
                       "links to their source instead of copying it (formal/README.md)")
    if (formal.FORMAL / "vendor" / "mathlib").exists():
        out.append("formal/vendor/mathlib holds files copied from Mathlib: link to them at the "
                   "pinned commit instead (formal/README.md)")
    return out


def pin_problems(sources, lean=ledger.LEAN):
    """Where the Lake project formal/lean pins other commits of Mathlib and Tau Ceti, or
    another Lean, than sources.yaml. The workflows build what lake-manifest.json says, and
    Lake only warns when it disagrees with lakefile.toml."""
    out = []
    required = tomllib.loads((lean / "lakefile.toml").read_text(encoding="utf-8"))["require"]
    locked = json.loads((lean / "lake-manifest.json").read_text(encoding="utf-8"))["packages"]
    for source, package in (("mathlib", "mathlib"), ("tauceti", "TauCeti")):
        pin = sources[source]["commit"]
        for name, packages in (("lakefile.toml", required), ("lake-manifest.json", locked)):
            rev = next((p.get("rev") for p in packages if p["name"] == package), None)
            if rev != pin:
                out.append(f"formal/lean/{name} has {package} at {rev}, sources.yaml pins {pin}: "
                           "change the pins together, then run lake update in formal/lean")
    toolchain = (lean / "lean-toolchain").read_text(encoding="utf-8").strip()
    if toolchain != sources["mathlib"]["lean"]:
        out.append(f"formal/lean/lean-toolchain is {toolchain}, sources.yaml has "
                   f"{sources['mathlib']['lean']}")
    return out


# What latex/tools/check_site.py takes for raw TeX on a page of the built site. A copy, so
# that this check needs no more than PyYAML; latex/tools/tests/test_link_notes.py keeps the
# two the same.
TEX = re.compile(r"\\[A-Za-z]{2,}|\\[()\[\]]|\$(?!\s)[^$]+?(?<!\s)\$|[_^]\{|"
                 r"\\['`\"^~=.]\{?\\?[A-Za-z]|\\[uvHtcdbkr]\s?(?:\{|\\[ij](?![A-Za-z]))|\\[oOlLij](?![A-Za-z])")
# What the sites make into a link in a note (formal.note_html, formal.note_markdown).
NOTE_REF = re.compile(r"\w+~\\ref\{[^}]+\}")
PLAIN = "readers see notes as plain text, so write formulas in Unicode, such as 2⁻ᴺ or xₙ₋₁"


def located(info):
    """Whether tools/locate.py found a declaration in its library's source: a record that
    only the Lean extraction wrote has no file, and the sites could not link to its source."""
    return info is not None and "file" in info


def toolkit_problems(label, links):
    """Check observable precedence. A missing upstream theorem needs human review."""
    if not any(item["source"] == "paperformalizer" for item in links):
        return []
    order = {"mathlib": 0, "tauceti": 1, "paperformalizer": 2}
    ranks = [order[item["source"]] for item in links if item["source"] in order]
    problems = []
    if ranks != sorted(ranks):
        problems.append(f"{label}: order links by Mathlib, Tau Ceti, PaperFormalizerToolkit")
    if formal.status(links) in formal.FORMALISED:
        problems.append(f"{label}: a counting library already covers this toolkit target")
    return problems


def spelling_problems(links):
    """Lean names that formal/links/ spells in two ways (`Foo.«structure»` and
    `Foo.structure`, say): their records are filed under one spelling only."""
    spelt = {}
    for ls in links.values():
        for l in ls:
            for d in l["decls"]:
                spelt.setdefault((l["source"], formal.name_parts(d)), set()).add(d)
    return [f"formal/links: {', '.join(sorted(ways))} are one Lean name of {src}; spell it "
            "in one way" for (src, _), ways in sorted(spelt.items()) if len(ways) > 1]


def raw_tex(note):
    """The raw TeX in a text that the sites show as it is, with the words around it, or None.
    The site check at the end of the build refuses it too, but only half an hour later."""
    m = TEX.search(note)
    return note[max(0, m.start() - 40):m.end() + 30].strip() if m else None


def upstream_problems(native):
    """The records of formal/upstream.yaml that do not name a file or declaration of
    formal/lean, a stage after candidate, a link for a proposal, or a known target."""
    files = {it["file"] for it in native}
    decls = {(it["file"], it["decl"]) for it in native}
    keys = {"file", "decl", "stage", "target", "link", "date", "note"}
    out = []
    for i, r in enumerate(formal.upstream_records(), 1):
        where = f"formal/upstream.yaml, record {i}"
        if not isinstance(r, dict):
            out.append(f"{where}: a record is a mapping (file, stage, ...)")
            continue
        if set(r) - keys:
            out.append(f"{where}: unknown keys {', '.join(sorted(set(r) - keys))}")
        if r.get("file") not in files:
            out.append(f"{where}: file {r.get('file')} is not a file of formal/lean/ModernMath "
                       "(give its path under formal/lean)")
        elif r.get("decl") and (r["file"], r["decl"]) not in decls:
            out.append(f"{where}: {r['decl']} is not declared in {r['file']}")
        if r.get("stage") not in formal.STAGES[1:]:
            out.append(f"{where}: stage must be one of {', '.join(formal.STAGES[1:])} "
                       "(a declaration without a record is a candidate)")
        if r.get("stage") in ("proposed", "accepted") and not r.get("link"):
            out.append(f"{where}: give the link of the proposal (link: https://...)")
        if r.get("target") and r["target"] not in formal.TARGETS:
            out.append(f"{where}: target must be one of {', '.join(formal.TARGETS)}")
        if r.get("date") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(r["date"])):
            out.append(f"{where}: give the date as YYYY-MM-DD")
        if raw_tex(str(r.get("note") or "")):
            out.append(f"{where}: the note has raw TeX, in \"{raw_tex(str(r['note']))}\"; {PLAIN}")
    return out


def main():
    latex = formal.ROOT / "latex"
    labels = set()
    for stem in layout.stems(latex):
        labels |= set(re.findall(r"\\label\{([^}]+)\}", (latex / "entries" / f"{stem}.tex").read_text(encoding="utf-8")))
    parts = {slug for slug, _, _ in layout.PARTS}
    sources = formal.sources()
    data = formal.data()
    problems = copy_problems(data)
    for src, d in data.items():
        if src in sources and d["commit"] != sources[src].get("commit"):
            problems.append(f"formal/data has {src} at {d['commit']}, sources.yaml pins "
                            f"{sources[src].get('commit')}: run formal/tools/locate.py")
    native = ledger.native()
    native_decls = {it["decl"] for it in native}
    links = formal.links()
    count = 0
    for label, ls in links.items():
        problems += toolkit_problems(label, ls)
        if label not in labels:
            problems.append(f"{label}: no such label in latex/entries")
        for l in ls:
            count += 1
            where = f"formal/links/{l['part']}.yaml, {label}"
            if l["part"] not in parts:
                problems.append(f"{where}: {l['part']} is not an area (latex/tools/layout.py)")
            if l["source"] not in sources:
                problems.append(f"{where}: unknown source {l['source']}")
                continue
            if l["match"] not in formal.MATCHES:
                problems.append(f"{where}: match must be one of {', '.join(formal.MATCHES)}")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", l["checked"]):
                problems.append(f"{where}: give the date the link was checked (checked: YYYY-MM-DD)")
            for ref in re.findall(r"\\ref\{([^}]+)\}", l["note"]):
                if ref not in labels:
                    problems.append(f"{where}: the note refers to {ref}, which is not a label")
            tex = raw_tex(NOTE_REF.sub(" ", l["note"]))
            if tex:
                problems.append(f"{where}: the note has raw TeX, in \"{tex}\"; {PLAIN}")
            if sources[l["source"]].get("kind") == "lean":
                for d in l["decls"]:
                    info = data.get(l["source"], {}).get("declarations", {}).get(d)
                    if not located(info):
                        problems.append(f"{where}: {d} was not located; run formal/tools/locate.py")
                    elif info.get("exported") is False:
                        problems.append(f"{where}: {d} is private to its file (module system), so "
                                        "readers cannot see it; link an exported declaration")
            if sources[l["source"]].get("kind") == "native":
                for d in l["decls"]:
                    if d not in native_decls:
                        problems.append(f"{where}: {d} is not a declaration of formal/lean/ModernMath")
    problems += spelling_problems(links)
    problems += upstream_problems(native)
    problems += lean_guards.problems()
    problems += pin_problems(sources)
    problems += lean_data.problems()
    problems += correspondence.problems(formal.ROOT, native, ledger.reviews())
    for p in problems:
        print(p)
    if problems:
        sys.exit(1)
    print(f"{count} links to formalisations, for {len(links)} statements: all checked.")


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")  # for a console that is not UTF-8
    main()
