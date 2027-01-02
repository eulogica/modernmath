"""The formalisations that ModernMath links to: one place that reads formal/.

    formal/sources.yaml        the libraries and lists, each pinned to a commit
    formal/links/<area>.yaml   for statements of an area, the declarations that
                               formalise them, checked by hand (see README.md)
    formal/data/<source>.json  where those declarations are in their library, for the
                               links to them, and what Lean says of them (axioms,
                               dependencies); written by locate.py and by the Lean
                               extraction. ModernMath copies none of their code.
    formal/lean/ModernMath     ModernMath's own Lean code (source "modernmath"), read
                               as it is, with its reviews (formal/reviews.yaml, through
                               ledger.py) and its way upstream (formal/upstream.yaml)
    formal/vendor/1000-plus/   the 1000+ theorems data (public domain)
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
import subprocess
import sys
import tomllib
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import certificate_checks  # noqa: E402  (stdlib only; shared with recheck.yml and certify.py)

import correspondence  # noqa: E402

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
    "paperformalizer": ("PaperFormalizerToolkit", "from PaperFormalizerToolkit, a library with "
                        "formalisations of research papers, some of which assume published theorems. "
                        "This link does not certify a result or count towards coverage"),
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
        review = ("review-none", "no current full approval",
                  "the latest record does not approve the current declaration and context", None)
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


def verification_manifest(folder):
    """The manifest that formal/tools/verify_certificates.py wrote for a certificate
    folder: beside it (never inside it, where formal-data could supply one), or where
    MODERNMATH_CERTIFICATE_VERIFICATION says. {} when there is none or it is unreadable."""
    folder = Path(folder)
    path = Path(os.environ.get("MODERNMATH_CERTIFICATE_VERIFICATION")
                or folder.parent / f"{folder.name}.verification.json")
    if folder.resolve() in path.resolve().parents:
        return {}
    try:
        m = certificate_checks.read_json(path)
    except (OSError, ValueError):
        return {}
    return m.get("certificates", {}) if isinstance(m, dict) else {}


def direct_pins(lakefile_text):
    """name -> rev of the direct requirements of a lakefile.toml."""
    return {p.get("name"): p.get("rev") for p in tomllib.loads(lakefile_text).get("require", [])}


def issuance_pins(c):
    """The direct dependency pins the certificate was issued with: from its dependency
    lock if it records one, otherwise from lakefile.toml at its commit (git history).
    None when they cannot be known."""
    if isinstance(c.get("dependency_lock"), dict):
        return {p.get("name"): p.get("rev") for p in c["dependency_lock"].get("packages", [])}
    out = subprocess.run(["git", "-C", str(ROOT), "show",
                          f"{c['modernmath']}:formal/lean/lakefile.toml"],
                         capture_output=True, text=True, encoding="utf-8")
    return direct_pins(out.stdout) if out.returncode == 0 else None


def read_certificates(folder=None):
    """label -> certificate, as certify.py wrote it, with what the build reads off the
    repository as it is now. Each property is decided on its own; none implies another:

      authenticated  its signed provenance was verified at this build, for exactly these
                     bytes and this tag (verification_manifest, verify_certificates.py);
                     `provenance` then holds the verified run and commit;
      changed        the Lean files the certificate read whose text has changed since,
                     and the local definition files added since;
      stale          whether those files, the Lean toolchain, the direct pins of Mathlib
                     and Tau Ceti, or the Mathlib commit of formal/sources.yaml have
                     changed since it was issued;
      consistent     whether, when it is not stale, its tag, label, declarations,
                     statements, coverage and comparator configuration reconcile with the
                     repository (certificate_checks.reconcile);
      coverage       as issued and reconciled: full or part (`not_yet_proved`);
      reviewed       whether a person has read every certified Lean statement as it is
                     now (formal/reviews.yaml, through ledger.py), which is never read
                     off the certificate and is never written by any tool;
      current        authenticated, not stale and consistent: shown under the statement;
      counts         current, full, mapped without gaps and reviewed: the result is flagged certified
                     (status.py);
      problems       why it does not count, for the tag page and the build log;
      url            where the certificate can be read and downloaded.

    A file that is not a valid certificate for the tag of its name, or whose tag and
    label do not name each other in latex/tags, or whose label another file also claims,
    is left out (rejected_certificates() says why)."""
    folder = Path(folder) if folder else CERTIFICATES
    out, rejected, claims = {}, {}, {}
    REJECTED.clear()
    if not folder.is_dir():
        return out
    mathlib = sources().get("mathlib", {}).get("commit")
    toolchain = (FORMAL / "lean" / "lean-toolchain").read_text(encoding="utf-8").strip()
    pins = direct_pins((FORMAL / "lean" / "lakefile.toml").read_text(encoding="utf-8"))
    registry = (ROOT / "latex" / "tags").read_text(encoding="utf-8")
    defs = sorted(p.relative_to(ROOT).as_posix()
                  for p in (FORMAL / "lean" / "ModernMath" / "Defs").rglob("*.lean"))
    verified = verification_manifest(folder)
    native = None
    manifest = certificate_checks.read_json(FORMAL / "lean" / "lake-manifest.json")
    rows = correspondence.inventory(ROOT)
    native_links = links()
    for path in sorted(folder.iterdir()):
        if not certificate_checks.CERTIFICATE_NAME.fullmatch(path.name):
            if path.suffix == ".json":
                rejected[path.name] = "not named <tag>.json"
            continue
        tag = path.name[:-5]
        try:
            c = certificate_checks.validate_certificate(certificate_checks.read_json(path), tag)
            certificate_checks.bind_tag(registry, tag, c["label"])
        except (OSError, ValueError, KeyError, TypeError) as exc:
            rejected[path.name] = str(exc)
            continue
        claims.setdefault(c["label"], []).append(path.name)
        problems = []
        record = verified.get(path.name) or {}
        sha = certificate_checks.file_sha256(path)
        c["authenticated"] = (record.get("authenticated") is True and record.get("sha256") == sha
                              and record.get("tag") == tag)
        c["provenance"] = record.get("attestation") if c["authenticated"] else None
        if not c["authenticated"]:
            problems.append("its signed provenance was not verified when the site was built"
                            + (f" ({record['reason']})" if record.get("reason") else ""))
        c["changed"] = [f for f, h in sorted(c["sources"].items())
                        if not (ROOT / f).is_file() or hashlib.sha256(
                            (ROOT / f).read_text(encoding="utf-8").encode("utf-8")).hexdigest() != h]
        c["changed"] += [f for f in defs if f not in c["sources"]]
        drift = []
        if c["toolchain"] != toolchain:
            drift.append(f"the Lean toolchain ({c['toolchain']}, now {toolchain})")
        if c.get("mathlib") != mathlib:
            drift.append("the Mathlib commit of formal/sources.yaml")
        then = issuance_pins(c)
        if then is None:
            drift.append("the dependency pins at issuance, which cannot be read")
        else:
            drift += [f"the pin of {name}" for name, rev in sorted(pins.items())
                      if then.get(name) != rev]
        if c.get("dependency_lock") != manifest:
            drift.append("the complete Lake dependency lock")
        c["drift"] = drift
        c["stale"] = bool(c["changed"] or drift)
        if c["changed"]:
            problems.append("Lean files changed since issuance: " + ", ".join(c["changed"]))
        problems += [f"{d} changed since issuance" for d in drift]
        c["consistent"] = False
        if not c["stale"]:
            try:
                certificate_checks.reconcile(c, ROOT)
                c["consistent"] = True
            except (OSError, ValueError, KeyError, TypeError) as exc:
                problems.append(f"it does not reconcile with the repository: {exc}")
        if native is None:
            import ledger  # here, since ledger imports this module
            native = ledger.classify(ledger.native(), ledger.reviews())
        stmt_file = c["statement_file"].removeprefix("formal/lean/")
        reviewed_now = {it["decl"] for it in native if it["file"] == stmt_file and it["group"] == 2}
        c["reviewed"] = all(d["decl"] in reviewed_now for d in c["certified"])
        c["current"] = c["authenticated"] and not c["stale"] and c["consistent"]
        c["correspondence"] = correspondence.coverage(c, rows, native_links)
        c["counts"] = (c["current"] and c["coverage"] == "full" and c["reviewed"]
                       and c["correspondence"] == "mapped")
        if c["correspondence"] != "mapped":
            problems.append("coverage of the mathematical statement is " + c["correspondence"])
        if c["coverage"] != "full":
            problems.append("it covers part of the Lean statements of the result")
        if not c["reviewed"]:
            problems.append("full independent review of the current Lean statements is pending")
        c["problems"] = problems
        c["url"] = CERTIFICATE_URL.format(name=path.name)
        out[c["label"]] = c
    for label, files in claims.items():
        if len(files) > 1:
            out.pop(label, None)
            for name in files:
                rejected[name] = f"label {label} is claimed by several files: {', '.join(files)}"
    REJECTED.update(rejected)
    for name, why in sorted(rejected.items()):
        print(f"certificate {name} left out: {why}", file=sys.stderr)
    return out


REJECTED = {}


def rejected_certificates():
    """file name -> why read_certificates left it out, after the last call."""
    return dict(REJECTED)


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
    """Separate the machine result from page coverage and human approval."""
    n = len(c.get("certified") or [])
    m = n + len(c.get("not_yet_proved") or [])
    if not c.get("current"):
        return f"The record lists {n} of {m} Lean targets. Verification against this edition is pending."
    scope = c.get("correspondence", "unmapped")
    if scope == "mapped":
        scope = "complete" if c["reviewed"] else "mapped, awaiting confirmation"
    review = "recorded" if c["reviewed"] else "pending"
    noun = "target" if m == 1 else "targets"
    return (f"{n} of {m} Lean {noun} checked. Mathematical coverage is {scope}. "
            f"Independent human review of the checked statements is {review}.")


def unproved_html(c):
    """The Lean targets that a certificate leaves open, or "". The list is that of the day of
    issue: when the files have changed since, a target of it may have been proved."""
    rest = c.get("not_yet_proved") or []
    if not rest:
        return ""
    lead = ("Not yet proved in Lean" if c.get("current")
            else "Not proved in Lean when this certificate was issued")
    return f"<p>{lead}: " + ", ".join(f"<code>{html.escape(x)}</code>" for x in rest) + ".</p>"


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
    `structure` without the quotes), while `A.«b.c»` (two components) and `A.b.c` (three)
    are different names. A string that Lean does not read as a name (a « never closed, an
    empty component) gives only a best guess: a « that is never closed is kept as written."""
    parts, cur, quoted = [], [], False
    for i, c in enumerate(name):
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
    parts.append("".join(cur))
    return tuple(parts)


def data():
    """source -> {"commit": ..., "declarations": {name: info}}, merging the Lean extraction."""
    out = {}
    for path in sorted((FORMAL / "data").glob("*.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        src = out.setdefault(d["source"], {"commit": d["commit"], "declarations": {}})
        for name, info in d["declarations"].items():
            src["declarations"].setdefault(name, {}).update(info)
    return out


def reached(steps, start):
    """Every name that start reaches through steps (name -> names), itself left out. The data
    of Lean keep in uses_linked only the last steps of a dependency (lean_data.py), and this
    gives back the whole list; from the lists of the older data, which were whole, it gives
    the same names."""
    seen, stack = {start}, [start]
    while stack:
        for name in steps.get(stack.pop(), ()):
            if name not in seen:
                seen.add(name)
                stack.append(name)
    seen.discard(start)
    return seen


def status(label_links):
    """The strongest match among a statement's links to Mathlib and Tau Ceti, or None."""
    order = ["same", "general", "definition", "partial", "statement", "related"]
    found = [l["match"] for l in label_links if l["source"] in COUNTING_SOURCES]
    return next((m for m in order if m in found), None)


def thousand_plus():
    return json.loads((FORMAL / "vendor" / "1000-plus" / "theorems.json").read_text(encoding="utf-8"))


def docs_url(src, decl):
    return src["docs"].format(decl=decl)


def source_url(src, info):
    return src["source"].format(commit=src["commit"], file=info["file"],
                                line=info.get("start", info["line"]), end=info.get("end", info["line"]))


def code_of(info):
    """The Lean code of a declaration of ModernMath's own library, as ledger.py reads it
    (docstring, attributes, statement and proof or definition). The code of Mathlib and
    Tau Ceti is not copied, so their declarations have none: the sites link to it."""
    return info.get("code", "")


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


def lean_dependencies_html(rows):
    """The statements whose formalisations the linked declarations rest on in Lean, folded and
    under a title of their own, so that nobody takes them for the dependencies of the statement
    or for a proof of it: a partial link may bring many. rows has (address, name, whether the
    text rests on the statement too)."""
    other = sum(not here for _, _, here in rows)
    links = ", ".join(f'<a href="{html.escape(to)}">{html.escape(name)}</a>'
                      + ("" if here else " (not used here)") for to, name, here in rows)
    return ('<details class="mm-fold lean-deps"><summary>Dependencies of the linked Lean declarations '
            f'({len(rows)})</summary><p>In Lean, the declarations above rest on the formalisations of '
            f'{links}.' + (' The text here does not rest on those marked "not used here".' if other else "")
            + "</p></details>")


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
        self.thousand = thousand_plus()
        self._steps = {}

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
        Lean, directly or not (from the Lean extraction; empty before it has run)."""
        source = link["source"]
        steps = self.steps(source)
        used = {u for d in link["decls"] for u in reached(steps, d)}
        return list(dict.fromkeys(x for u in sorted(used) for x in self.labels_of(source, u)))

    def steps(self, source):
        """Declaration -> the linked declarations that its record names in uses_linked, for
        a library read with Lean (none for ModernMath's own code)."""
        if source not in self._steps:
            self._steps[source] = {
                name: info["uses_linked"] for name, info
                in self.data.get(source, {}).get("declarations", {}).items() if info.get("uses_linked")}
        return self._steps[source]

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
        if source == "paperformalizer":
            name += " (does not certify the result)"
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
                out.append((d, self.decl_url(l["source"], d), f'{src["name"]}: {d}'))
        return out

    def listed(self, decls):
        """Entries of Mathlib's lists of theorems naming one of decls, as locate.py read
        them at the pinned commit: [(list, id, title, url)]."""
        seen, out = set(), []
        src = self.sources["mathlib"]
        for d in decls:
            for name, key, title in self.info("mathlib", d).get("lists", []):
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
