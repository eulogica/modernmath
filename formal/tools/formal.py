"""The formalisations that ModernMath links to: one place that reads formal/.

    formal/sources.yaml        the libraries and lists, each pinned to a commit
    formal/links/<area>.yaml   for statements of an area, the declarations that
                               formalise them, checked by hand (see README.md)
    formal/data/<source>.json  what ModernMath reproduces of those declarations
                               (written by locate.py and by the Lean extraction)
    formal/lean/ModernMath     ModernMath's own Lean code (source "modernmath"), read
                               as it is, with its reviews (formal/reviews.yaml, through
                               ledger.py) and its way upstream (formal/upstream.yaml)
    formal/vendor/             unmodified copies of the lists, with their licences
    _certificates/             the certificates of ModernMath's Lean proofs, fetched by
                               the build of the site from the branch formal-data, where
                               .github/workflows/certify.yml writes them (another folder
                               can be named in MODERNMATH_CERTIFICATES)

Used by latex/tools/postprocess.py, latex/tools/proof_tree_page.py and
myst/tools/site_map.py, and by the tools beside this file.
"""
import hashlib
import html
import json
import os
import re
from pathlib import Path

import yaml

FORMAL = Path(__file__).resolve().parent.parent
ROOT = FORMAL.parent

# How a declaration relates to the statement it is linked to, as told to readers.
MATCHES = {
    "same": "formalised",
    "general": "formalised in greater generality",
    "partial": "partly formalised",
    "definition": "defined",
    "statement": "stated without proof",
    "related": "related declaration",
}
# The matches that count a statement as formalised (in the proof trees and counts).
FORMALISED = {"same", "general", "definition"}
# The libraries whose links count: Mathlib, and Tau Ceti, whose code ModernMath accepts as
# it is (LEAN-PLAN.md, "Decided"). ModernMath's own code counts through its certificates
# and reviewed statements, not through a link (LEAN-PLAN.md, "What a reader will see").
COUNTING_SOURCES = {"mathlib", "tauceti"}

# Where a declaration of Lean code comes from, as told to readers: (flag, explanation).
PROVENANCE = {
    "mathlib": ("Mathlib", "imported from Mathlib, the community library of formalised "
                "mathematics, whose maintainers review its code before it is merged"),
    "tauceti": ("Tau Ceti", "imported from Tau Ceti, a library downstream of Mathlib written by "
                "AI contributors and checked by machine, which ModernMath accepts without review"),
    "modernmath": ("ModernMath", "native to ModernMath: written for the encyclopaedia, in "
                   "formal/lean, and meant, after revision, for Mathlib or for Tau Ceti"),
}

# The way upstream of ModernMath's own Lean code (formal/upstream.yaml): where it is meant
# to go, by its folder, and how far it has gone.
UPSTREAM = FORMAL / "upstream.yaml"
TARGETS = {"mathlib": "Mathlib", "tauceti": "Tau Ceti"}
STAGES = ("candidate", "revising", "proposed", "accepted")


def upstream_target(file):
    """Where a file of formal/lean is meant to go: Mathlib for ModernMath/ForMathlib/, whose
    files mirror Mathlib's layout and depend only on Mathlib; Tau Ceti, as the Lean code of
    a roadmap, for the Defs, Statements and Proofs files of the entries."""
    return "mathlib" if file.startswith("ModernMath/ForMathlib/") else "tauceti"


def upstream_records():
    doc = yaml.safe_load(UPSTREAM.read_text(encoding="utf-8")) if UPSTREAM.exists() else None
    return (doc or {}).get("upstream") or []


def upstream_of(decl, file, records=None):
    """The way upstream of a declaration of formal/lean in file: the last record for it,
    else the last record for its whole file, else a candidate for the target of its
    folder. A dict with target and stage, and link, date and note when the record has
    them."""
    records = upstream_records() if records is None else records
    mine = [r for r in records if isinstance(r, dict) and r.get("file") == file and r.get("decl") == decl]
    whole = [r for r in records if isinstance(r, dict) and r.get("file") == file and not r.get("decl")]
    r = (mine or whole or [{}])[-1]
    out = dict(target=r.get("target") or upstream_target(file), stage=r.get("stage") or "candidate")
    for k in ("link", "date", "note"):
        if r.get(k):
            out[k] = str(r[k])
    return out


def upstream_phrase(u):
    """How far a declaration has gone upstream, in words."""
    to = TARGETS[u["target"]]
    road = "Mathlib" if u["target"] == "mathlib" else "a Tau Ceti roadmap"
    return {"candidate": f"candidate for {road}",
            "revising": f"being revised for {road}",
            "proposed": f"proposed to {to}",
            "accepted": f"accepted in {to}"}[u["stage"]]


def native_flags(it):
    """The review and the way upstream of a declaration of ModernMath's own code (an item
    of Formal.native), as flags [(css class, text, explanation, link or None)]."""
    if it["group"] == 2:
        review = ("review-done", f"reviewed by {it['review']}",
                  "a person has read this code against the encyclopaedia (formal/reviews.yaml)",
                  None)
    elif it["review"]:
        review = ("review-none", "changed since its review",
                  "the code has changed since a person read it, so it awaits a new review "
                  "(formal/reviews.yaml)", None)
    else:
        review = ("review-none", "not reviewed by a person",
                  "no person has read this code against the encyclopaedia yet "
                  "(formal/reviews.yaml)", None)
    u = it["upstream"]
    upstream = (f"upstream-{u['stage']}", upstream_phrase(u),
                "the way of this code to Mathlib or Tau Ceti (formal/upstream.yaml)"
                + (f": {u['note']}" if u.get("note") else ""), u.get("link"))
    return [review, upstream]


# The certificates of ModernMath's Lean proofs (LEAN-PLAN.md, "What a certificate is").
CERTIFICATES = Path(os.environ.get("MODERNMATH_CERTIFICATES") or ROOT / "_certificates")
CERTIFICATE_URL = "https://github.com/eulogica/modernmath/blob/formal-data/certificates/{name}"


def read_certificates(folder=None):
    """label -> certificate, as certify.py wrote it, with what the build reads off the
    repository as it is now:

      changed   the Lean files the certificate read whose text has changed since;
      stale     whether those files, or the Mathlib commit of formal/sources.yaml, have
                changed: a stale certificate is shown for the record and counts for
                nothing until the workflow issues a new one;
      reviewed  whether a person has read every certified Lean statement as it is now
                (formal/reviews.yaml, through ledger.py), which may have happened after
                the certificate was issued;
      counts    a certificate that is not stale, certifies every Lean statement of its
                result and is reviewed: the result is then flagged certified (status.py);
      url       where the certificate can be read and downloaded."""
    folder = Path(folder) if folder else CERTIFICATES
    out = {}
    if not folder.is_dir():
        return out
    mathlib = sources().get("mathlib", {}).get("commit")
    native = None
    for path in sorted(folder.glob("*.json")):
        try:
            c = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(c, dict) or not c.get("label"):
            continue
        c["changed"] = [f for f, h in sorted((c.get("sources") or {}).items())
                        if not (ROOT / f).is_file() or hashlib.sha256(
                            (ROOT / f).read_text(encoding="utf-8").encode("utf-8")).hexdigest() != h]
        c["stale"] = bool(c["changed"]) or c.get("mathlib") != mathlib
        if native is None:
            import ledger  # here, since ledger imports this module
            native = ledger.classify(ledger.native(), ledger.reviews())
        stmt_file = (c.get("statement_file") or "").removeprefix("formal/lean/")
        current = {it["decl"] for it in native if it["file"] == stmt_file and it["group"] == 2}
        certified = c.get("certified") or []
        c["reviewed"] = bool(certified) and all(d.get("decl") in current for d in certified)
        c["counts"] = not c["stale"] and c.get("coverage") == "full" and c["reviewed"]
        c["url"] = CERTIFICATE_URL.format(name=path.name)
        out[c["label"]] = c
    return out


def certificates():
    """read_certificates() of the build's folder, read once."""
    global _CERTIFICATES
    if _CERTIFICATES is None:
        _CERTIFICATES = read_certificates()
    return _CERTIFICATES


_CERTIFICATES = None


def certified_labels():
    """The results whose certificates count for the flags (read_certificates)."""
    return {label for label, c in certificates().items() if c["counts"]}


def certificate_phrase(c):
    """What a certificate says, in one phrase for the line under its statement on both
    sites: "proved in ModernMath's Lean library and checked by machine; its Lean
    statement is not yet reviewed by a person"."""
    n = len(c.get("certified") or [])
    m = n + len(c.get("not_yet_proved") or [])
    what = ("proved in ModernMath's Lean library" if c.get("coverage") == "full"
            else f"proved in part in ModernMath's Lean library ({n} of {m} Lean statements)")
    its = "its Lean statement" if n == 1 else "its Lean statements"
    review = (f"{its} reviewed by a person" if c.get("reviewed")
              else f"{its} {'is' if n == 1 else 'are'} not yet reviewed by a person")
    return f"{what} and checked by machine; {review}"


def sources():
    return yaml.safe_load((FORMAL / "sources.yaml").read_text(encoding="utf-8"))


def links():
    """label -> list of links {source, decls, match, note, checked}, in file order."""
    out = {}
    for path in sorted((FORMAL / "links").glob("*.yaml")):
        for label, items in (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).items():
            for it in items:
                decls = it["decl"] if isinstance(it["decl"], list) else [it["decl"]]
                out.setdefault(label, []).append(dict(
                    source=it.get("source", "mathlib"), decls=decls, match=it["match"],
                    note=" ".join((it.get("note") or "").split()), checked=str(it.get("checked", "")),
                    part=path.stem))
    return out


def name_parts(name):
    """The components of a Lean name, as Lean reads them (`String.toName`): the name is
    split at its dots, except inside «...», which quotes one component, dots included.
    So `A.«structure»` and `A.structure` are the same name (Lean prints a keyword such as
    `structure` without the quotes, as in formal/data/mathlib-lean.json), while `A.«b.c»`
    (two components) and `A.b.c` (three) are different names. A string that Lean does not
    read as a name (a « never closed, an empty component) gives only a best guess: a « that
    is never closed is kept as written."""
    parts, cur, quoted, i = [], [], False, 0
    while i < len(name):
        c = name[i]
        if quoted:
            if c == "»":
                quoted = False
            else:
                cur.append(c)
        elif c == "«" and "»" in name[i + 1:]:
            quoted = True
        elif c == ".":
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(c)
        i += 1
    parts.append("".join(cur))
    return tuple(parts)


def merge(documents, spellings=()):
    """source -> {"commit": ..., "declarations": {name: info}} from the documents of
    formal/data (locate.py's and the Lean extraction's), joining the records of one
    declaration by its Lean name (name_parts), not by how each tool spells it. A
    declaration is filed under its spelling in spellings, the names that formal/links/
    gives (which locate.py found as written in the library's source), else under its
    first spelling; the names in uses_linked are written the same way. If formal/links/
    spells one name in two ways (check.py reports it), the first in sorted order is used."""
    out = {}
    for d in documents:
        src = out.setdefault(d["source"], {"commit": d["commit"], "declarations": {}})
        mine = {}
        for s in sorted(spellings.get(d["source"], ())) if spellings else ():
            mine.setdefault(name_parts(s), s)
        index = src.setdefault("_index", {})
        for name, info in d["declarations"].items():
            key = name_parts(name)
            spelt = index.setdefault(key, mine.get(key, name))
            info = dict(info)
            if "uses_linked" in info:
                info["uses_linked"] = [mine.get(name_parts(u), u) for u in info["uses_linked"]]
            src["declarations"].setdefault(spelt, {}).update(info)
    for src in out.values():
        del src["_index"]
    return out


def data():
    """source -> {"commit": ..., "declarations": {name: info}}, merging the Lean extraction
    (merge: the records of a declaration are joined by its Lean name, and filed under the
    spelling of formal/links/)."""
    documents = [json.loads(p.read_text(encoding="utf-8"))
                 for p in sorted((FORMAL / "data").glob("*.json"))]
    spellings = {}
    for ls in links().values():
        for l in ls:
            spellings.setdefault(l["source"], set()).update(l["decls"])
    return merge(documents, spellings)


def status(label_links):
    """The strongest match among a statement's links to Mathlib and Tau Ceti, or None."""
    order = ["same", "general", "definition", "partial", "statement", "related"]
    found = [l["match"] for l in label_links if l["source"] in COUNTING_SOURCES]
    return next((m for m in order if m in found), None)


def lists():
    """Mathlib's lists of theorems: decl -> [(list, id, title)]."""
    out = {}
    for name in ("100", "1000"):
        doc = yaml.safe_load((FORMAL / "vendor" / "mathlib" / "docs" / f"{name}.yaml").read_text(encoding="utf-8"))
        for key, entry in doc.items():
            decls = entry.get("decls") or entry.get("decl") or []
            for d in decls if isinstance(decls, list) else [decls]:
                out.setdefault(d, []).append((name, str(key), entry.get("title", "")))
    return out


def thousand_plus():
    return json.loads((FORMAL / "vendor" / "1000-plus" / "theorems.json").read_text(encoding="utf-8"))


def docs_url(src, decl):
    return src["docs"].format(decl=decl)


def source_url(src, info):
    return src["source"].format(commit=src["commit"], file=info["file"],
                                line=info.get("start", info["line"]), end=info.get("end", info["line"]))


def code_of(info):
    """The Lean code of a declaration as written in its library: the full code when
    tools/locate.py has read it (docstring, attributes, statement and proof or
    definition), else the docstring and the statement."""
    if info.get("code"):
        return info["code"]
    text = f"/-- {info['doc']} -/\n" if info.get("doc") else ""
    return text + info.get("statement", "")


def highlighted(code):
    """The Lean code as HTML, highlighted by Pygments (its Lean 4 lexer) when it is
    installed, else escaped; to go inside <pre><code>."""
    import html
    try:
        from pygments import highlight
        from pygments.formatters import HtmlFormatter
        from pygments.lexers import Lean4Lexer
    except ImportError:
        return html.escape(code)
    return highlight(code, Lean4Lexer(), HtmlFormatter(nowrap=True))


def highlight_css(scope):
    """The stylesheet of the Pygments highlighting, under the CSS selector scope ("" when
    Pygments is not installed)."""
    try:
        from pygments.formatters import HtmlFormatter
    except ImportError:
        return ""
    css = HtmlFormatter(style="friendly").get_style_defs(scope)
    return "\n".join(line for line in css.splitlines() if line.startswith(scope))


def note_html(note, ref):
    """A note, with \\ref{label} made into a link by ref(label) -> (text, href)."""
    out, last = [], 0
    for m in re.finditer(r"(\w+)~\\ref\{([^}]+)\}", note):
        out.append(html.escape(note[last:m.start()]))
        text, href = ref(m.group(2))
        out.append(f'<a href="{html.escape(href)}">{html.escape(m.group(1))} {html.escape(text)}</a>'
                   if href else html.escape(f"{m.group(1)} {text}"))
        last = m.end()
    out.append(html.escape(note[last:]))
    return "".join(out)


def flags_html(flags):
    """Flags (Formal.flags, native_flags) as badges, each explained in its title."""
    out = []
    for cls, text, about, link in flags:
        badge = f'<span class="lean-flag {cls}" title="{html.escape(about)}">{html.escape(text)}</span>'
        out.append(f'<a href="{html.escape(link)}">{badge}</a>' if link else badge)
    return " ".join(out)


def flags_markdown(flags):
    """Flags as words for MyST, such as "ModernMath; not reviewed by a person; candidate
    for a Tau Ceti roadmap"."""
    return "; ".join(f"[{text}]({link})" if link else text for _, text, _, link in flags)


def note_markdown(note):
    """A note for MyST: \\ref{label} becomes a reference to the label's anchor."""
    return re.sub(r"(\w+)~\\ref\{([^}]+)\}",
                  lambda m: f"[{m.group(1)}](#{m.group(2).replace(':', '-', 1)})", note)


class Formal:
    """Everything the sites need about the formalisations, read once."""

    def __init__(self):
        self.sources = sources()
        self.links = links()
        self.data = data()
        self.lists = lists()
        self.thousand = thousand_plus()

    def labels_of(self, source, decl):
        """The statements that a declaration is linked to."""
        if not hasattr(self, "_labels"):
            self._labels = {}
            for label, ls in self.links.items():
                for l in ls:
                    for d in l["decls"]:
                        self._labels.setdefault((l["source"], d), []).append(label)
        return self._labels.get((source, decl), [])

    def lean_uses(self, link):
        """The statements whose formalisations the declarations of a link depend on in
        Lean (from the Lean extraction; empty before it has run)."""
        out = []
        for d in link["decls"]:
            for u in self.info(link["source"], d).get("uses_linked", []):
                out += [x for x in self.labels_of(link["source"], u) if x not in out]
        return out

    def info(self, source, decl):
        if source == "modernmath":
            return self.native_info(decl)
        return self.data.get(source, {}).get("declarations", {}).get(decl, {})

    @property
    def native(self):
        """Every declaration of ModernMath's own Lean code (formal/lean/ModernMath), as
        formal/tools/ledger.py reads it: decl, file (under formal/lean), kind, line, start,
        end, code, labels, copyright, authors, its group and review in the ledger, and its
        way upstream."""
        if not hasattr(self, "_native"):
            import ledger  # here, since ledger imports this module
            records = upstream_records()
            self._native = ledger.classify(ledger.native(), ledger.reviews())
            for it in self._native:
                it["upstream"] = upstream_of(it["decl"], it["file"], records)
        return self._native

    def native_info(self, decl):
        """The declaration of ModernMath's own code named decl: the one in a Defs or
        Statements file when a Proofs file repeats it, since statements are what readers
        compare with the encyclopaedia."""
        found = sorted((it for it in self.native if it["decl"] == decl),
                       key=lambda it: "/Proofs/" in it["file"])
        return found[0] if found else {}

    def decl_url(self, source, decl):
        """Where a reader can read a declaration: its documentation, or, for a library
        without documentation pages such as ModernMath's own, its source."""
        src = self.sources[source]
        if src.get("docs"):
            return docs_url(src, decl)
        info = self.info(source, decl)
        return source_url(src, info) if info.get("file") else src["repository"]

    def flags(self, source, decl):
        """The flags of a declaration shown to readers: [(css class, text, explanation,
        link or None)]. Its provenance; for ModernMath's own code, also its review by a
        person (formal/reviews.yaml) and its way upstream (formal/upstream.yaml)."""
        name, about = PROVENANCE[source]
        out = [(f"prov-{source}", name, about, None)]
        if source == "modernmath" and self.native_info(decl):
            out += native_flags(self.native_info(decl))
        return out

    def status(self, label):
        return status(self.links.get(label, []))

    def formalised(self, label):
        return self.status(label) in FORMALISED

    def short(self, label):
        """One line for the links under a statement: [(text, href, title)] and the phrase."""
        out = []
        for l in self.links.get(label, []):
            src = self.sources[l["source"]]
            for d in l["decls"]:
                out.append((d, docs_url(src, d), f'{src["name"]}: {d}'))
        return out

    def listed(self, decls):
        """Entries of Mathlib's lists naming one of decls: [(list, id, title, url)]."""
        seen, out = set(), []
        src = self.sources["mathlib"]
        for d in decls:
            for name, key, title in self.lists.get(d, []):
                if (name, key) not in seen:
                    seen.add((name, key))
                    out.append((name, key, title, src["lists"][name].format(id=key)))
        return out

    def other_systems(self, wikidata):
        """Formalisations of a 1000+ theorem in systems other than Lean: [(system, url)]."""
        rec = self.thousand.get(wikidata, {})
        out = []
        for system, entries in (rec.get("formalisations") or {}).items():
            if system == "lean":
                continue
            for e in entries if isinstance(entries, list) else [entries]:
                url = e.get("url") if isinstance(e, dict) else None
                out.append((system, url))
        return out
