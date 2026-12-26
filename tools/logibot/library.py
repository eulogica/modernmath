#!/usr/bin/env python3
"""The library of LogiBot: what it can look up in ModernMath, and nothing else.

It reads the files of the search of the site (latex/tools/search.py): the index, and the text
of the statements and proofs. So LogiBot finds the statements, numbers, titles, tags and flags
that the site shows. Beside them, sources.json has what each statement uses, the introductions
of the pages, and the statements and proofs in LaTeX, which is what LogiBot reads: the text of
the search is made for finding words, and loses the form of formulas (\\binom{2n}{n} is "2nn").

search() ranks statements and pages for the words of a query (BM25 over the title, the
title of the page, the name, the text and the proof, each with its weight). Unlike the
search box, it does not ask that every word of the query be found, so a question or a
description of a result will do. read() gives a statement in full, with what it uses and
what uses it, or the contents of a page or of an area. Both return text for the agent, and
the labels that the text shows, by which the server checks what LogiBot cites.

Usage:
  python tools/logibot/library.py search "nobody gets their own hat back"
  python tools/logibot/library.py read thm:derangement-limit
  python tools/logibot/library.py build <folder>     writes the files that it reads, for a server
"""
import json
import math
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SITE = ROOT / "_site" / "logibot-pilot"   # not under version control (.gitignore)

KIND = {"definition": "Definition", "theorem": "Theorem", "proposition": "Proposition",
        "corollary": "Corollary", "lemma": "Lemma", "conjecture": "Conjecture",
        "example": "Example", "remark": "Remark"}
FLAG = {"c": "certified by a proof assistant", "p": "published", "o": "only in preprints"}

# Field: (weight, how much a long field counts against a match).
FIELDS = {"title": (4.0, 0.4), "page": (1.6, 0.3), "name": (1.5, 0.0), "text": (1.0, 0.6),
          "proof": (0.25, 0.8)}
K1 = 1.4
LONGEST = 3500    # characters of a statement or a proof that read() gives
MOST_LINKS = 15   # statements used, and using, that read() names
SILENT = re.compile(r"\\(?:uses|proves|illustrates|index|hypertarget|phantomsection)\*?\{[^}]*\}")
LABEL = re.compile(r"\\label\{([^}]*)\}")
COMMAND = re.compile(r"\\[A-Za-z]+")

GREEK = {"α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "epsilon", "ϵ": "epsilon",
         "ζ": "zeta", "η": "eta", "θ": "theta", "ϑ": "theta", "ι": "iota", "κ": "kappa",
         "λ": "lambda", "μ": "mu", "ν": "nu", "ξ": "xi", "ο": "omicron", "π": "pi", "ϖ": "pi",
         "ρ": "rho", "ϱ": "rho", "σ": "sigma", "ς": "sigma", "τ": "tau", "υ": "upsilon",
         "φ": "phi", "ϕ": "phi", "χ": "chi", "ψ": "psi", "ω": "omega"}
SPECIAL = {"ℓ": " ell ", "∞": " infty ", "∂": " partial ", "ℵ": " aleph ", "∇": " nabla ", "ł": "l", "Ł": "l",
           "ø": "o", "Ø": "o", "ß": "ss", "æ": "ae", "œ": "oe"}
SMALL = set("""a an and any are as at be been by can could define defined do does each every exist
exists for from give given has have how i if in into is it its let me mean meaning of on one or
result results say says show some such suppose tell that the their then there these they this
to under was we what when where whether which who whose why will with would you about theorem
prove proof proved statement""".split())


def words(text):
    """The words of a text as search.js compares them (words() there): no accents, lower
    case, Greek letters spelt out, numbers such as 18A05.1.3 kept whole."""
    s = "".join(SPECIAL.get(c, c) for c in str(text or ""))
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = "".join(f" {GREEK[c]} " if c in GREEK else c for c in s)
    return re.findall(r"[a-z0-9]+(?:\.[0-9]+)*", s)


def stem(w):
    """A word without its plural or the endings that a description changes most: "compactness"
    and "compact", "colourings" and "colouring", "homogeneity" and "homogeneous" meet."""
    if len(w) < 5 or not w.isalpha():
        return w
    for end, new in (("ities", "ity"), ("ies", "y"), ("sses", "ss"), ("ices", "ex"), ("nesses", "")):
        if w.endswith(end):
            w = w[:-len(end)] + new
            break
    else:
        if w.endswith("s") and not w.endswith(("ss", "us", "is")):
            w = w[:-1]
    for end, new in (("iveness", "ive"), ("ness", ""), ("neity", "neou"), ("neous", "neou"),
                     ("ability", "abl"), ("ibility", "ibl"), ("able", "abl"), ("ible", "ibl"),
                     ("ization", "iz"), ("isation", "iz"), ("izable", "iz"), ("isable", "iz"),
                     ("ised", "iz"), ("ized", "iz"), ("ise", "iz"), ("ize", "iz")):
        if w.endswith(end) and len(w) - len(end) >= 4:
            return w[:-len(end)] + new
    return w


def terms(text):
    return [stem(w) for w in words(text)]


def short(text, most):
    text = text.strip()
    if len(text) <= most:
        return text
    return text[:most].rsplit(" ", 1)[0] + " …"


class Library:
    """The statements, pages and areas of ModernMath, for one build of the search."""

    def __init__(self, index, text, sources):
        if text["labels"] != [s[0] for s in index["statements"]] or \
                index.get("text", {}).get("id", text["id"]) != text["id"] or sources.get("id") != text["id"]:
            raise ValueError("The index, the text and sources.json are not of the same build: "
                             "delete _site/logibot-pilot and start again")
        self.commit = index["commit"]
        self.areas, self.pages, self.rows = index["areas"], index["entries"], index["statements"]
        self.text = text["statements"]
        self.proof = self._joined(text["proofs"])
        self.number = {s[0]: i for i, s in enumerate(self.rows)}
        self.source = sources["statements"]
        self.proof_source = self._joined([self.number[label], t] for label, t in sources["proofs"]
                                         if label in self.number)
        self.intro = {i: sources["pages"][e[0]] for i, e in enumerate(self.pages) if e[0] in sources["pages"]}
        self.uses = {k: [u for u in v if u in self.number] for k, v in sources["uses"].items()}
        self.used_by = {}
        for label, used in self.uses.items():
            for u in used:
                self.used_by.setdefault(u, []).append(label)
        self.on_page = {}
        for i, s in enumerate(self.rows):
            self.on_page.setdefault(s[5], []).append(i)
        self._name_everything()
        self._weigh()

    @staticmethod
    def _joined(proofs):
        """number of a statement -> its proofs, as one text."""
        out = {}
        for i, t in proofs:
            out[i] = f"{out[i]}\n{t}" if i in out else t
        return out

    @classmethod
    def open(cls, site=SITE):
        folder = Path(site) / "search"
        index = json.loads((folder / "index-v2.json").read_text(encoding="utf-8"))
        text = json.loads((folder / index["text"]["file"]).read_text(encoding="utf-8"))
        sources = json.loads((folder / "sources.json").read_text(encoding="utf-8"))
        return cls(index, text, sources)

    # -------------------------------------------------------------- names
    def _name_everything(self):
        """What a reader or the agent may call a statement ("s"), a page ("e") or an area
        ("a"): its label, tag, number or code, in lower case."""
        self.names = {}

        def name(key, item):
            if key:
                self.names.setdefault(str(key).lower(), item)
        for i, s in enumerate(self.rows):
            name(s[0], ("s", i))
        for i, s in enumerate(self.rows):
            name(s[2], ("s", i))
            name(s[4], ("s", i))
        for i, e in enumerate(self.pages):
            if not e[8]:
                name(e[1], ("e", i))
                name(e[7], ("e", i))
                name(e[0], ("e", i))
                for tag in (e[9] or "").split() + (e[10] or "").split():
                    name(tag, ("e", i))
        for i, a in enumerate(self.areas):
            name(a[2], ("a", i))
            name(a[0], ("a", i))
            name(a[2][:2], ("a", i))

    def find(self, name):
        """The (type, number) of what a name names, or None."""
        key = str(name or "").strip().strip("[]").strip().lower()
        if key in self.names:
            return self.names[key]
        return self.names.get(re.sub(r"^(?:page|area|tag|" + "|".join(KIND) + r")\s+", "", key))

    def key(self, item):
        """The one name by which the agent cites it: a label, a page number, an area code."""
        kind, i = item
        return self.rows[i][0] if kind == "s" else self.pages[i][1] if kind == "e" else self.areas[i][2]

    def called(self, item):
        """Its name as the site prints it."""
        kind, i = item
        if kind == "s":
            s = self.rows[i]
            return f"{KIND.get(s[1], s[1])} {s[2]}" + (f" ({s[3]})" if s[3] else "")
        if kind == "e":
            return f"{self.pages[i][1]} {self.pages[i][2]}"
        return f"{self.areas[i][2]} {self.areas[i][1]}"

    # -------------------------------------------------------------- ranking
    def _weigh(self):
        """For each term, the statements and pages that hold it, with its weight in each."""
        docs = []
        for i, s in enumerate(self.rows):
            page = self.pages[s[5]] if s[5] >= 0 else None
            docs.append((("s", i), {
                "title": terms(s[3]), "page": terms(page[2]) if page and not page[8] else [],
                "name": terms(s[0].split(":", 1)[-1].replace("-", " ")) + [s[1]],
                "text": terms(self.text[i]), "proof": terms(self.proof.get(i, ""))}))
        for i, e in enumerate(self.pages):
            if e[8]:
                continue
            titles = " ".join(self.rows[k][3] for k in self.on_page.get(i, []))
            about = COMMAND.sub(" ", self.intro.get(i, ""))
            docs.append((("e", i), {"title": terms(e[2]), "page": [], "text": terms(f"{titles} {about}"),
                                    "name": words(f"{e[4]} {e[5]}"), "proof": []}))
        self.docs = [d[0] for d in docs]
        mean = {f: max(1.0, sum(len(d[1][f]) for d in docs) / len(docs)) for f in FIELDS}
        self.postings = {}
        for n, (_, fields) in enumerate(docs):
            weight = {}
            for f, (w, b) in FIELDS.items():
                if not fields[f]:
                    continue
                down = 1 - b + b * len(fields[f]) / mean[f]
                for t, times in Counter(fields[f]).items():
                    weight[t] = weight.get(t, 0.0) + w * times / down
            for t, x in weight.items():
                self.postings.setdefault(t, []).append((n, x))

    def _terms_of(self, query):
        all_ = terms(query)
        few = [t for w, t in zip(words(query), all_) if w not in SMALL and (len(w) > 1 or w.isdigit())]
        return list(dict.fromkeys(few or all_))

    def rank(self, query, kinds=None, area=None):
        """[(score, item)], best first, for one query."""
        ts = self._terms_of(query)
        scores = {}
        for t in ts:
            held = self.postings.get(t, [])
            if not held:
                continue
            idf = math.log(1 + (len(self.docs) - len(held) + 0.5) / (len(held) + 0.5))
            for n, x in held:
                scores[n] = scores.get(n, 0.0) + idf * x * (K1 + 1) / (K1 + x)
        out = []
        for n, s in scores.items():
            item = self.docs[n]
            if not self._wanted(item, kinds, area):
                continue
            if item[0] == "s" and self.rows[item[1]][7]:
                s *= 1.05   # a main result, one that no other statement uses
            out.append((s, item))
        out.sort(key=lambda x: (-x[0], x[1]))
        named = self.find(query)
        if named and self._wanted(named, kinds, area):
            top = out[0][0] + 1 if out else 1.0
            out = [(top, named)] + [x for x in out if x[1] != named]
        return out

    def _wanted(self, item, kinds, area):
        kind, i = item
        if kinds and (self.rows[i][1] if kind == "s" else {"e": "page", "a": "area"}[kind]) not in kinds:
            return False
        if area is None:
            return True
        if kind == "a":
            return i == area
        page = i if kind == "e" else self.rows[i][5]
        return page >= 0 and self.pages[page][3] == area

    def fuse(self, queries, kinds=None, area=None):
        """The results of several queries as one list: what comes high in many comes first."""
        if len(queries) == 1:
            return [item for _, item in self.rank(queries[0], kinds, area)]
        total = {}
        for q in queries:
            for place, (_, item) in enumerate(self.rank(q, kinds, area)[:60]):
                total[item] = total.get(item, 0.0) + 1 / (8 + place)
        return sorted(total, key=lambda x: (-total[x], x))

    # -------------------------------------------------------------- the two tools
    def search(self, queries, kinds=None, area=None, limit=12):
        """(text, labels): the best results of one query or of several wordings of one."""
        queries = [q for q in ([queries] if isinstance(queries, str) else queries) if str(q).strip()]
        if not queries:
            return "Give at least one query.", []
        where = None
        if area:
            found = self.find(area)
            if not found or found[0] != "a":
                return f"ModernMath has no area “{area}”. Areas are given by code, such as 46-XX.", []
            where = found[1]
        items = self.fuse(queries, set(kinds or []), where)
        if not items:
            return "Nothing in ModernMath matches these words.", []
        shown = items[:max(1, min(int(limit), 25))]
        lines = [self._line(item) for item in shown]
        absent = [w for q in queries for w in words(q)
                  if w.isalpha() and len(w) > 2 and w not in SMALL and stem(w) not in self.postings]
        if absent:
            lines.insert(0, "Nowhere in ModernMath: " + ", ".join(dict.fromkeys(absent)) + ".")
        if len(items) > len(shown):
            lines.append(f"({len(items) - len(shown)} weaker matches are not shown.)")
        return "\n".join(lines), [self.key(x) for x in shown]

    def _line(self, item):
        kind, i = item
        if kind == "e":
            about = f"\n    {short(self.intro[i], 260)}" if self.intro.get(i) else ""
            return f"[[{self.key(item)}]] Page {self.called(item)} · {self._area_of(i)}{about}"
        if kind == "a":
            return f"[[{self.key(item)}]] Area {self.called(item)}"
        s = self.rows[i]
        flag = f" · {FLAG[s[6]]}" if s[6] in FLAG else ""
        page = f" · on page {self.called(('e', s[5]))}" if s[5] >= 0 and not self.pages[s[5]][8] else ""
        return f"[[{s[0]}]] {self.called(item)}{page}{flag}\n    {short(self.source[i], 300)}"

    def _area_of(self, page):
        a = self.pages[page][3]
        return f"{self.areas[a][2]} {self.areas[a][1]}" if a >= 0 else "About ModernMath"

    def read(self, names, proofs=False):
        """(text, labels): each statement in full, or the contents of a page or an area."""
        out, labels = [], []
        for name in ([names] if isinstance(names, str) else names)[:8]:
            item = self.find(name)
            if item is None:
                out.append(f"ModernMath has nothing called “{name}”.")
                continue
            text, more = self._read(item, proofs)
            out.append(text)
            labels += [self.key(item), *more]
        return "\n\n".join(out) or "Give at least one name.", list(dict.fromkeys(labels))

    def _read(self, item, proofs):
        kind, i = item
        if kind == "a":
            pages = [("e", k) for k, e in enumerate(self.pages) if e[3] == i and not e[8]]
            lines = [f"[[{self.key(p)}]] {self.called(p)}" for p in pages]
            return "\n".join([f"[[{self.key(item)}]] Area {self.called(item)}: {len(pages)} pages", *lines]), \
                [self.key(p) for p in pages]
        if kind == "e":
            e = self.pages[i]
            on = [("s", k) for k in self.on_page.get(i, [])]
            lines = [f"[[{self.key(s)}]] {self.called(s)}" for s in on]
            codes = " ".join(filter(None, [e[4], e[5]]))
            return "\n".join([f"[[{self.key(item)}]] Page {self.called(item)} · {self._area_of(i)} · MSC2020 {codes}",
                              *([short(self.intro[i], LONGEST)] if self.intro.get(i) else []), *lines]), \
                [self.key(s) for s in on]
        label = self.rows[i][0]
        lines = [self._line(item).split("\n")[0], short(self.source[i], LONGEST)]
        if proofs:
            lines.append("Proof. " + short(self.proof_source[i], LONGEST) if i in self.proof_source
                         else "ModernMath gives no proof of it.")
        near = []
        for title, found in (("Uses", self.uses.get(label, [])), ("Used by", self.used_by.get(label, []))):
            if found:
                some = [("s", self.number[u]) for u in found[:MOST_LINKS]]
                near += [self.key(s) for s in some]
                rest = f"; and {len(found) - len(some)} more" if len(found) > len(some) else ""
                lines.append(f"{title}: " + "; ".join(f"[[{self.key(s)}]] {self.called(s)}" for s in some) + rest)
        return "\n".join(lines), near


# ------------------------------------------------------------------ the files
def stamp():
    """What the files were built from: the commit and the uncommitted changes of the sources."""
    def git(*args):
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True).stdout
    sources = ("--", "latex", "msc", ":!latex/tools/tests")
    changed = git("diff", "HEAD", *sources) + git("status", "--porcelain", *sources)
    return git("rev-parse", "HEAD").decode().strip() + ("+" + sha256(changed).hexdigest()[:12] if changed else "")


def as_written(tex, names):
    """The LaTeX of a statement, a proof or an introduction, on one line, with the numbers of
    what it refers to and without what prints nothing. names is search.names_of()."""
    import search
    import site_map

    def number(m):
        found = [names.get(x.strip()) for x in m.group(1).split(",")]
        return ", ".join(found) if all(found) else m.group(0)
    s = SILENT.sub(" ", site_map.without_literature(tex))
    s = search.REF.sub(number, s)
    s = LABEL.sub(lambda m: " " if m.group(1) in names else m.group(0), s)   # an equation keeps its label
    s = search.CITE.sub(lambda m: f" [{m.group(2) or m.group(1) or '…'}]", s)
    return re.sub(r"\s+", " ", s).strip()


def introduction(tex):
    """The text of a page between its title and its first list, statement or subsection."""
    import site_map
    at = tex.find("\\section{")
    if at < 0:
        return ""
    rest = tex[site_map.balanced(tex, at + len("\\section"))[1]:]
    end = re.search(r"\\(?:begin\{(?!equation|align|gather|multline)|(?:sub)?section\b)", rest)
    before = (rest[:end.start()] if end else rest).strip()
    paragraphs = re.split(r"\n\s*\n", before)
    if end and len(paragraphs) > 1 and re.match(r"(This|The) page (contains|has)\b", paragraphs[-1].strip()):
        paragraphs.pop()   # it introduces the list of the statements
    return "\n".join(paragraphs)


def build(site=SITE):
    """Writes the search of the site and sources.json into site/search; about 20 seconds."""
    sys.path.insert(0, str(ROOT / "latex" / "tools"))
    import layout
    import search
    import site_map
    src = site_map.read(layout.LATEX)
    text = search.build_text(src)
    out = search.write(site, search.build(src), text)
    uses = {label: list(dict.fromkeys(d["statement"] + d["proof"])) for label, d in src["deps"].items()
            if d["statement"] or d["proof"]}
    names = search.names_of(src)
    pages = {}
    for e in src["entries"]:
        tex = (Path(layout.LATEX) / "entries" / f"{e['file']}.tex").read_text(encoding="utf-8")
        pages[e["file"]] = as_written(introduction(re.sub(r"(?<!\\)%.*", "", tex)), names)
    sources = dict(id=text["id"], stamp=stamp(), uses=uses, pages=pages,
                   statements=[as_written(search.skip_title(s["text"]), names) for s in src["statements"]],
                   proofs=[[p["target"], as_written(p["text"], names)] for p in src["proofs"]])
    (out / "sources.json").write_text(json.dumps(sources, ensure_ascii=False, separators=(",", ":")),
                                      encoding="utf-8", newline="\n")
    return out


def ready(site=SITE):
    """The library, built first if its files are missing or are not those of the sources."""
    try:
        old = json.loads((Path(site) / "search" / "sources.json").read_text(encoding="utf-8")).get("stamp")
    except (OSError, ValueError):
        old = None
    if old != stamp():
        print("logibot: building the search of ModernMath (about 20 seconds)...", file=sys.stderr, flush=True)
        build(site)
    return Library.open(site)


def main(argv):
    if len(argv) < 2 or argv[0] not in ("search", "read", "build"):
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    if argv[0] == "build":
        build(argv[1])
        print(f"logibot: {len(Library.open(argv[1]).rows)} statements in {argv[1]}")
        return
    library = ready()
    print((library.search if argv[0] == "search" else library.read)(argv[1:])[0])


if __name__ == "__main__":
    main(sys.argv[1:])
