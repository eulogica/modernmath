"""The formalisations that ModernMath links to: one place that reads formal/.

    formal/sources.yaml        the libraries and lists, each pinned to a commit
    formal/links/<area>.yaml   for statements of an area, the declarations that
                               formalise them, checked by hand (see README.md)
    formal/data/<source>.json  what ModernMath reproduces of those declarations
                               (written by locate.py and by the Lean extraction)
    formal/vendor/             unmodified copies of the lists, with their licences

Used by latex/tools/postprocess.py, latex/tools/proof_tree_page.py and
myst/tools/site_map.py, and by the tools beside this file.
"""
import functools
import html
import json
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


def sources():
    """key -> the entry of sources.yaml, with its key added (formal.docs_url needs it)."""
    raw = yaml.safe_load((FORMAL / "sources.yaml").read_text())
    return {k: dict(v, key=k) if isinstance(v, dict) else v for k, v in raw.items()}


def links():
    """label -> list of links {source, decls, match, note, checked}, in file order."""
    out = {}
    for path in sorted((FORMAL / "links").glob("*.yaml")):
        for label, items in (yaml.safe_load(path.read_text()) or {}).items():
            for it in items:
                decls = it["decl"] if isinstance(it["decl"], list) else [it["decl"]]
                out.setdefault(label, []).append(dict(
                    source=it.get("source", "mathlib"), decls=decls, match=it["match"],
                    note=" ".join((it.get("note") or "").split()), checked=str(it.get("checked", "")),
                    part=path.stem))
    return out


def data():
    """source -> {"commit": ..., "declarations": {name: info}}, merging the Lean extraction."""
    out = {}
    for path in sorted((FORMAL / "data").glob("*.json")):
        d = json.loads(path.read_text())
        src = out.setdefault(d["source"], {"commit": d["commit"], "declarations": {}})
        for name, info in d["declarations"].items():
            src["declarations"].setdefault(name, {}).update(info)
    return out


def status(label_links):
    """The strongest match among a statement's links, or None."""
    order = ["same", "general", "definition", "partial", "statement", "related"]
    found = [l["match"] for l in label_links]
    return next((m for m in order if m in found), None)


def lists():
    """Mathlib's lists of theorems: decl -> [(list, id, title)]."""
    out = {}
    for name in ("100", "1000"):
        doc = yaml.safe_load((FORMAL / "vendor" / "mathlib" / "docs" / f"{name}.yaml").read_text())
        for key, entry in doc.items():
            decls = entry.get("decls") or entry.get("decl") or []
            for d in decls if isinstance(decls, list) else [decls]:
                out.setdefault(d, []).append((name, str(key), entry.get("title", "")))
    return out


def thousand_plus():
    return json.loads((FORMAL / "vendor" / "1000-plus" / "theorems.json").read_text())


def docs_url(src, decl):
    """The documentation page of a declaration. A pattern with {path} (the declaration's
    file without `.lean`, for documentation found by module, such as PaperLib's) reads
    the file from formal/data/; before tools/locate.py has located the declaration it
    gives the documentation's index."""
    pattern = src["docs"]
    if "{path}" not in pattern:
        return pattern.format(decl=decl)
    info = _located().get(src.get("key"), {}).get("declarations", {}).get(decl, {})
    if "file" not in info:
        return pattern.split("{path}")[0] + "index.html"
    return pattern.format(decl=decl, path=info["file"].removesuffix(".lean"))


@functools.lru_cache(maxsize=None)
def _located():
    return data()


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
        return self.data.get(source, {}).get("declarations", {}).get(decl, {})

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
