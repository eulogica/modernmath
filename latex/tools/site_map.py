#!/usr/bin/env python3
"""Data for the map of the encyclopaedia, read from the LaTeX sources.

The LaTeX version shows the map on its front page, drawn by the widget
myst/widgets/encyclopaedia-map.mjs, through postprocess.py. This
module reads latex/modernmath.tex and the entries of every part (standard library only, so it
runs before anything is built) and returns:

  * the pages ("entries", one \\section each), grouped into the strands below, with their
    labels ("page": 18A05.1, see layout.page_labels()) and their places in the document
    ("n", from 1), which order the pages and tell them apart in the code;
  * every statement with its number (the label of its page, then one counter for all
    statements of the page: 18A05.1.3), title, kind, source text and the page where its
    proof is ("section" and "proved_in" give the place in the document of a page);
  * what each statement and each proof declares with \\uses;
  * the proofs in document order, with the statement each one proves, whether the
    proof comes straight after it, and their source text;
  * the figures, with their numbers, captions and images, and the statements whose
    proofs each one illustrates (\\illustrates);
  * the subsections, and the subsection of each statement and each proof.

map_data() turns these into the widget's data.
relocated() tells both sites where to show each proof: every proof is shown, folded,
under its statement, and cites the statements it uses by link.
myst/tools/site_map.py also gives the statements of the MyST version these
numbers, so that both versions number every statement alike.
"""

import bisect
import re
import unicodedata
from pathlib import Path

import layout

# The strands of the map are named in each part's part.tex (latex/tools/layout.py):
# each begins at the entry named there and runs to the next; a new entry joins the
# strand of the entry before it. The introduction of a part is in no strand.

KINDS = ("definition", "theorem", "proposition", "corollary", "lemma", "conjecture",
         "example", "remark")
RESULTS = ("theorem", "proposition", "corollary", "conjecture")
TOKEN = re.compile(r"\\section\{|\\begin\{(%s|proof)\}" % "|".join(KINDS))
LABEL = re.compile(r"\\label\{([^}]*)\}")
USES = re.compile(r"\\uses\{([^}]*)\}")
PROVES = re.compile(r"\\proves\{([^}]*)\}")
FIGURE = re.compile(r"\\begin\{figure\}(.*?)\\end\{figure\}", re.S)
ILLUSTRATES = re.compile(r"\\illustrates\{([^}]*)\}")
# The lines that give the literature of a statement or a proof (AGENTS.md, "People, works and
# links", rule 4). Those of COUNTED say where the statement is from and what it rests on: the
# flags, the proof trees and the roadmaps read them. Those of BESIDE give works that do not
# state the result as it stands here, or do not prove it, so nothing may rest on them.
COUNTED = ("earliest", "origin", "source")
BESIDE = ("othername", "othermeaning", "otherhypotheses", "flawed")
LITERATURE = re.compile(r"\\(%s)(?=\{)" % "|".join(COUNTED + BESIDE))
QUOTED = re.compile(r"\\(?:earliest|origin)\{")   # a statement that says where it is from
IMAGE = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}")
SUBSECTION = re.compile(r"\\subsection\{")
NESTED = re.compile(r"\\begin\{")
CITE = re.compile(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}")


def cite_keys(text):
    """The keys that text cites, in order."""
    return list(dict.fromkeys(k.strip() for c in CITE.findall(text) for k in c.split(",") if k.strip()))


def without_literature(text, commands=COUNTED + BESIDE):
    """text without its lines of literature, such as \\origin{...}, which print nothing where
    they stand; with commands, without the lines of these only."""
    out, at = [], 0
    for m in LITERATURE.finditer(text):
        if m.start() >= at and m.group(1) in commands:
            out.append(text[at:m.start()])
            at = balanced(text, m.end())[1]
    return "".join(out) + text[at:]


def literature(text):
    """The works that text gives in the lines of COUNTED, such as \\origin{...}, each with its
    locator as plain text ("" for none), in order: [(key, "Theorem 2.1")]."""
    out = []
    for m in LITERATURE.finditer(without_literature(text, BESIDE)):
        inner = balanced(m.string, m.end())[0]
        for c in re.finditer(r"\\cite(?:\[((?:[^\[\]]|\[[^\]]*\])*)\])?\{([^}]*)\}", inner):
            out += [(k.strip(), locator(c.group(1))) for k in c.group(2).split(",") if k.strip()]
    return list(dict.fromkeys(out))


def locator(tex):
    """The locator of a citation, the [...] of \\cite[...]{...}, as plain text:
    "Chapter I, §2, pp. 5–7"."""
    return plain(re.sub(r"\\S(?![A-Za-z])[\s~]*", "§", " ".join((tex or "").split())))


def balanced(text, i):
    """The text between the brace at text[i] and its match, and the index after it."""
    depth, j = 0, i
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[i + 1:j], j + 1
        j += 1
    return text[i + 1:], len(text)


def optional_arg(text, i):
    """The optional argument [ ... ] at text[i], if any; brackets inside braces are skipped."""
    while i < len(text) and text[i] in " \t":
        i += 1
    if i >= len(text) or text[i] != "[":
        return ""
    depth, j = 0, i + 1
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif c == "]" and depth == 0:
            return text[i + 1:j]
        j += 1
    return ""


SYMBOLS = {"infty": "∞", "ell": "ℓ", "omega": "ω", "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ",
           "varepsilon": "ε", "epsilon": "ε", "zeta": "ζ", "theta": "θ", "vartheta": "ϑ",
           "lambda": "λ", "Lambda": "Λ", "mu": "μ", "xi": "ξ", "pi": "π",
           "sigma": "σ", "tau": "τ", "varphi": "φ", "phi": "φ", "Phi": "Φ", "ast": "*",
           "times": "×", "otimes": "⊗", "rtimes": "⋊", "le": "≤", "leq": "≤", "ge": "≥",
           "geq": "≥", "to": "→", "colon": ":", "ldots": "…", "cdots": "⋯", "lt": "<", "gt": ">",
           "cong": "≅", "subseteq": "⊆", "in": "∈", "nu": "ν", "rho": "ρ", "Omega": "Ω",
           "sim": "∼", "dashv": "⊣", "Gamma": "Γ", "dots": "…", "cdot": "·", "neq": "≠",
           "Delta": "Δ", "Pi": "Π", "Sigma": "Σ", "kappa": "κ", "aleph": "ℵ", "wp": "℘", "partial": "∂",
           "nabla": "∇"}
BLACKBOARD = {"Z": "ℤ", "N": "ℕ", "Q": "ℚ", "R": "ℝ", "C": "ℂ", "T": "𝕋", "S": "𝕊"}
SCRIPT = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐ𝒥𝒦ℒℳ𝒩𝒪𝒫𝒬ℛ𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵"))
WRAPPERS = r"mathrm|operatorname|mathcal|mathfrak|mathbf|mathsf|mathit|text|textup|textrm|" \
           r"textit|textbf|emph|boldsymbol|underline|overline"
SUB_FROM, SUB_TO = "0123456789+-=()aeoxhklmnpstij", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₕₖₗₘₙₚₛₜᵢⱼ"
SUP_FROM, SUP_TO = "0123456789+-=()ni*", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ*"
ACCENTS = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303",
           "=": "\u0304", ".": "\u0307", "v": "\u030c", "u": "\u0306", "H": "\u030b",
           "c": "\u0327", "r": "\u030a"}
# Letters that TeX writes as commands; TeX drops the spaces after such a command.
LETTERS = {"o": "ø", "O": "Ø", "l": "ł", "L": "Ł", "ss": "ß", "ae": "æ", "AE": "Æ", "oe": "œ", "OE": "Œ",
           "aa": "å", "AA": "Å"}


def _subscript(t):
    if all(c in SUB_FROM for c in t):
        return t.translate(str.maketrans(SUB_FROM, SUB_TO))
    return t if len(t) == 1 and not t.isascii() else "_" + t


def _superscript(t, unicode=True):
    if t == "*":
        return "*"
    if unicode and all(c in SUP_FROM for c in t):
        return t.translate(str.maketrans(SUP_FROM, SUP_TO))
    return "^" + t


def _math(t, superscripts=True):
    t = re.sub(r"(\\[A-Za-z]+)(?=\\)", r"\1 ", t)   # \rtimes\mathrm{Sym}: \rtimes ends there
    t = re.sub(r"\\mathbb(?:\{(\w)\}|\s+(\w))",   # \mathbb{N} or \mathbb N
               lambda k: BLACKBOARD.get(k.group(1) or k.group(2), k.group(1) or k.group(2)), t)
    t = re.sub(r"\\mathcal\{(\w)\}", lambda k: SCRIPT.get(k.group(1), k.group(1)), t)
    t = re.sub(r"\\(?:%s)\s*\{([^{}]*)\}" % WRAPPERS, r"\1", t)
    t = re.sub(r"\\(?:%s)(?![A-Za-z])" % WRAPPERS, "", t)   # \mathbf H, \boldsymbol\Pi
    t = re.sub(r"\\([A-Za-z]+)", lambda k: SYMBOLS.get(k.group(1), k.group(1)), t)
    t = re.sub(r"_(\d)", lambda k: _subscript(k.group(1)), t)   # first, for L_{\omega_1\omega}
    t = re.sub(r"_\{([^{}]*)\}|_(\S)", lambda k: _subscript(k.group(1) or k.group(2)), t)
    t = re.sub(r"\^\{([^{}]*)\}|\^(\S)",
               lambda k: _superscript(k.group(1) or k.group(2), superscripts), t)
    return t.replace("{", "").replace("}", "").replace(" ", "").replace("\\", "")


def untex(text, superscripts=True):
    """The text with each piece of maths ($...$ or \\(...\\)) written in Unicode and the rest
    left alone: for places that show text as it is, such as browser tab titles, the MyST
    page titles and the MyST bibliography. With superscripts=False, superscripts stay as
    "^1" (mystmd's bibliographies print "¹" as a plain "1")."""
    return re.sub(r"\$(?!\s)([^$]+?)(?<!\s)\$|\\\((.*?)\\\)",
                  lambda m: _math(m.group(1) or m.group(2), superscripts), text)


# \texorpdfstring{as the page shows it}{for the bookmarks of the PDF}, with braces in either.
ARGUMENT = r"\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}"
TEXORPDF = re.compile(r"\\texorpdfstring\s*" + ARGUMENT + r"\s*" + ARGUMENT)


def plain(tex):
    """A title as plain text: citations dropped, TeX reduced to letters and symbols. Of
    \\texorpdfstring{$\\ell^1$}{l1} it keeps the first, as the page shows it: ℓ¹."""
    s = TEXORPDF.sub(r"\1", tex or "")
    s = re.sub(r"~?(?:\\protect\s*)?\\cite[pt]?\*?(?:\[[^\]]*\])*\{[^}]*\}", "", s)
    s = re.sub(r"\\protect\b\s*", "", s)
    # \'{\i} and \'\i, an accent on the i without its dot: as \'{i}.
    s = re.sub(r"(\\[`'^\"~=.uv])\s*(?:\{\\([ij])\s*\}|\\([ij])(?![A-Za-z])\s*)",
               lambda m: f"{m.group(1)}{{{m.group(2) or m.group(3)}}}", s)
    s = re.sub(r"\\([`'^\"~=.]|[vuHcr](?=[{\s]))\s*\{?([A-Za-z])\}?",
               lambda m: unicodedata.normalize("NFC", m.group(2) + ACCENTS[m.group(1)]), s)
    s = re.sub(r"\\(%s)(?![A-Za-z])\s*" % "|".join(LETTERS), lambda m: LETTERS[m.group(1)], s)
    s = s.replace("---", "—").replace("--", "–").replace("~", " ")
    s = re.sub(r"\$([^$]*)\$|\\\((.*?)\\\)", lambda m: _math(m.group(1) or m.group(2) or ""), s)
    s = re.sub(r"\\(?:%s)\s*\{([^{}]*)\}" % WRAPPERS, r"\1", s)
    s = re.sub(r"\\([A-Za-z]+)", lambda k: SYMBOLS.get(k.group(1), k.group(1)), s)
    s = s.replace("{", "").replace("}", "").replace("\\", "").replace("'", "’")
    s = re.sub(r"\(\s*\)", "", re.sub(r"\s+", " ", s))
    s = re.sub(r" ([,;.:])", r"\1", s)
    return s.strip().rstrip(",;").strip()


def read(latex_dir, *, selection=None):
    """Entries, statements, dependencies and proof locations, from the LaTeX sources."""
    latex_dir = Path(latex_dir)
    if selection is None:
        files = layout.stems(latex_dir)
        page = layout.page_labels(latex_dir)
    else:
        # A bounded export with labels from the full document.
        files, page = list(selection), selection
    entries, statements, deps, proved_in, aliases, proofs = [], [], {}, {}, {}, []
    figures, subsections = [], []
    raw = []  # (label, where, uses) before aliases are resolved
    section = 0
    for stem in files:
        text = (latex_dir / "entries" / f"{stem}.tex").read_text(encoding="utf-8")
        text = re.sub(r"(?<!\\)%.*", "", text)
        breaks = [i for i, c in enumerate(text) if c == "\n"]
        # Figures are numbered within their page, as latex/modernmath.tex sets \\thefigure.
        for k, fm in enumerate(FIGURE.finditer(text), 1):
            body = fm.group(1)
            cap = body.find("\\caption{")
            caption = balanced(body, cap + len("\\caption"))[0] if cap >= 0 else ""
            lab, img, ill = LABEL.search(body), IMAGE.search(body), ILLUSTRATES.search(body)
            figures.append(dict(label=lab.group(1) if lab else "", num=f"{page[stem]}.{k}",
                                file=stem, section=section + 1, caption=caption,
                                image=img.group(1) if img else "",
                                illustrates=[x.strip() for x in ill.group(1).split(",")
                                             if x.strip()] if ill else []))
        # The subsections of the file, numbered within their page; the file's
        # section starts at its \\section, whose number is the one after the current.
        subs = []
        for k, sm in enumerate(SUBSECTION.finditer(text), 1):
            title, after = balanced(text, sm.end() - 1)
            lab = re.match(r"\s*\\label\{([^}]*)\}", text[after:])
            subs.append(sm.start())
            label = lab.group(1) if lab else ""
            subsections.append(dict(label=label, title=title.strip(),
                                    num=f"{page[stem]}.{k}", file=stem, section=section + 1))
        first_sub = len(subsections) - len(subs)

        def subsection_at(pos):
            k = sum(1 for start in subs if start <= pos)
            return first_sub + k - 1 if k else None

        counter, last = 0, None
        prev_end, prev_label = 0, None  # the statement environment just closed
        for m in TOKEN.finditer(text):
            if m.group(0) == "\\section{":
                title, after = balanced(text, m.end() - 1)
                section += 1
                counter = 0
                prev_label = None
                lab = LABEL.match(text, after)
                entries.append(dict(file=stem, n=section, page=page[stem], title=plain(title),
                                    label=lab.group(1) if lab else ""))
                continue
            line = 1 + bisect.bisect_left(breaks, m.start())
            env = m.group(1)
            end = text.find(f"\\end{{{env}}}", m.end())
            body = text[m.end():end if end >= 0 else len(text)]
            if env == "proof":
                pv = PROVES.search(body)
                target = pv.group(1).strip() if pv else last
                if target:
                    raw.append((target, "proof", USES.findall(body), section))
                follows = (target is not None and target == prev_label
                           and not text[prev_end:m.start()].strip())
                proofs.append(dict(file=stem, line=line, target=target, section=section, follows=follows,
                                   subsection=subsection_at(m.start()),
                                   cites=cite_keys(body), text=body,
                                   uses=[x.strip() for u in USES.findall(body)
                                         for x in u.split(",") if x.strip()]))
                continue
            counter += 1
            title = optional_arg(text, m.end())
            nested = NESTED.search(body)
            own = body[:nested.start()] if nested else body
            labels = LABEL.findall(own)
            prev_end = end + len(f"\\end{{{env}}}") if end >= 0 else len(text)
            prev_label = labels[-1] if labels else None
            if not labels:
                continue
            # Several labels: the statement is known by the last, as on the LaTeX site.
            label = last = labels[-1]
            for other in labels[:-1]:
                aliases[other] = label
            raw.append((label, "statement", USES.findall(own), section))
            statements.append(dict(label=label, line=line, kind=env, num=f"{page[stem]}.{counter}",
                                   title=plain(title), cited=bool(QUOTED.search(own)),
                                   cites=cite_keys(title + without_literature(body, BESIDE)), text=body,
                                   section=section, file=stem,
                                   subsection=subsection_at(m.start())))
    for label, where, found, sec in raw:
        label = aliases.get(label, label)
        d = deps.setdefault(label, {"statement": [], "proof": []})
        if where == "proof":
            proved_in.setdefault(label, sec)
        for u in found:
            d[where] += [aliases.get(x.strip(), x.strip()) for x in u.split(",") if x.strip()]
    for d in deps.values():
        d["statement"] = list(dict.fromkeys(d["statement"]))
        d["proof"] = [u for u in dict.fromkeys(d["proof"]) if u not in d["statement"]]
    for p in proofs:
        p["target"] = aliases.get(p["target"], p["target"])
        p["uses"] = list(dict.fromkeys(aliases.get(u, u) for u in p["uses"]))
    return dict(entries=entries, statements=statements, deps=deps, proved_in=proved_in,
                aliases=aliases, proofs=proofs, figures=figures,
                subsections=subsections)


def relocated(src):
    """The proofs that do not come straight after their statement, which both sites
    show under it instead (folded, as every proof): for each statement, its proofs of
    this kind, as (index in src["proofs"], proof). In the sources these are proofs
    that a preprint gives after the lemmas they use, as the entries adapted from it
    keep them."""
    st = {s["label"]: s for s in src["statements"]}
    out = {}
    for i, p in enumerate(src["proofs"]):
        if p["target"] in st and not p["follows"]:
            out.setdefault(p["target"], []).append((i, p))
    return out


def transitive_reduction(edges):
    succ = {}
    for u, v in edges:
        succ.setdefault(u, set()).add(v)

    def reaches(a, b, skip):
        seen, stack = set(), [a]
        while stack:
            x = stack.pop()
            for y in succ.get(x, ()):
                if (x, y) == skip or y in seen:
                    continue
                if y == b:
                    return True
                seen.add(y)
                stack.append(y)
        return False
    return sorted((u, v) for u, v in edges if not reaches(u, v, (u, v)))


def induced(keep, pred):
    """Edges (u, v) between kept statements such that v rests on u through statements
    that are not kept, transitively reduced."""
    edges = set()
    for v in keep:
        seen, stack = set(), list(pred.get(v, ()))
        while stack:
            u = stack.pop()
            if u in seen or u == v:
                continue
            seen.add(u)
            if u in keep:
                edges.add((u, v))
            else:
                stack.extend(pred.get(u, ()))
    return transitive_reduction(edges)


KIND_NAME = {"theorem": "Theorem", "proposition": "Proposition", "corollary": "Corollary",
             "lemma": "Lemma", "definition": "Definition", "conjecture": "Conjecture",
             "example": "Example", "remark": "Remark"}


def reduce_edges(edges):
    """The edges whose ends no other path joins, removed one at a time, so that what
    reaches what is kept even where the edges form cycles."""
    after = {}  # the kept edges: each start with its ends
    for u, v in edges:
        after.setdefault(u, set()).add(v)

    def reaches(a, b):
        seen, stack = {a}, [a]
        while stack:
            for v in after.get(stack.pop(), ()):
                if v not in seen:
                    if v == b:
                        return True
                    seen.add(v)
                    stack.append(v)
        return False

    for u, v in sorted(edges):
        after[u].discard(v)
        if not reaches(u, v):
            after[u].add(v)
    return {(u, v) for u, ends in after.items() for v in ends}


def myst_slug(stem):
    return layout.myst_slug(stem)


def map_data(src):
    """The widget's data, with links relative to the front page of the LaTeX version."""
    starts = dict(layout.strands())
    strands, strand_of = [], {}
    current = False  # whether the entry is in a strand: not after a part's introduction
    for e in src["entries"]:
        if layout.is_intro(e["file"]):
            current = False
            continue
        if e["file"] in starts:
            strands.append(dict(title=starts[e["file"]], entries=[], part=layout.part_of(e["file"])))
            current = True
        if strands and current:
            strands[-1]["entries"].append(e["n"])
            strand_of[e["n"]] = len(strands) - 1
    entry = {e["n"]: e for e in src["entries"]}
    st = {s["label"]: s for s in src["statements"]}

    def href(e, label=None):
        page = e["label"].replace(":", "-") + ".html"
        return page + (f"#{label}" if label else "")

    pred, users = {}, {}
    for v, d in src["deps"].items():
        for u in d["statement"] + d["proof"]:
            if u in st and v in st and u != v:
                pred.setdefault(v, set()).add(u)
                users.setdefault(u, set()).add(v)
    main = {l for l, s in st.items() if s["kind"] == "theorem" and not any(
        st[w]["kind"] in ("theorem", "proposition", "corollary", "lemma", "definition")
        for w in users.get(l, ()))}
    topical = {l for l, s in st.items() if s["section"] in strand_of}
    results = {l for l in topical if st[l]["kind"] in RESULTS}
    with_defs = results | {l for l in topical if st[l]["kind"] == "definition"}
    import status as result_status  # status.py imports this module
    flag = result_status.classify(src)
    nodes = []
    for s in src["statements"]:
        if s["label"] not in with_defs:
            continue
        p = src["proved_in"].get(s["label"])
        nodes.append(dict(id=s["label"], kind=s["kind"].capitalize(), num=s["num"],
                          title=s["title"], entry=s["section"], main=s["label"] in main,
                          cited=s["cited"] and p is None,
                          proofIn=p if p and p != s["section"] else None,
                          status=flag.get(s["label"]),
                          href=href(entry[s["section"]], s["label"])))
    eedges = set()
    for v, us in pred.items():
        for u in us:
            a, b = st[u]["section"], st[v]["section"]
            if a != b and a in strand_of and b in strand_of:
                eedges.add((a, b))
    entries = [dict(n=e["n"], page=e["page"], title=e["title"], href=href(e), strand=strand_of[e["n"]],
                    mains=sum(1 for l in main if st[l]["section"] == e["n"]),
                    statements=sum(1 for s in src["statements"] if s["section"] == e["n"]))
               for e in src["entries"] if e["n"] in strand_of]
    # The parts, in order, with their strands and introductions; a part rests on another
    # when a statement or proof of one of its entries uses a statement of the other.
    slugs = [slug for slug, _, _ in layout.PARTS if any(s["part"] == slug for s in strands)]
    for s in strands:
        s["part"] = slugs.index(s["part"])
    intro = {layout.part_of(e["file"]): e for e in src["entries"] if e["file"].endswith("/00-about")}
    parts = [dict(title=layout.PART_TITLE[slug], href=href(intro[slug]) if slug in intro else "",
                  strands=[i for i, s in enumerate(strands) if s["part"] == k])
             for k, slug in enumerate(slugs)]
    part_of_entry = {n: strands[i]["part"] for n, i in strand_of.items()}
    pedges = sorted({(part_of_entry[a], part_of_entry[b]) for a, b in eedges
                     if part_of_entry[a] != part_of_entry[b]})
    return dict(parts=parts, partEdges=[list(e) for e in pedges],
                strands=strands, entries=entries, entryEdges=sorted(reduce_edges(eedges)),
                nodes=nodes, edges=induced(results, pred), edgesWithDefs=induced(with_defs, pred),
                proofTree="../proof-tree/")


def links_summary(lean, sources=False):
    """The title of the folded box after each statement, on both sites
    (myst/tools/site_map.py and postprocess.py): what the statement and its proof use,
    what uses it, its formalisations (lean), where the literature has it (sources, see
    statement_sources.py) and the links to its other views. It names only what the box holds."""
    return layout.series(["Dependencies", "links"] + ["Lean"] * bool(lean) + ["sources"] * bool(sources))
