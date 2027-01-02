#!/usr/bin/env python3
"""Where the entries name people and works, and where they link to (AGENTS.md, "People, works
and links").

The text of an entry is mathematics: it names a person only in the name of a mathematical
object (Glimm's theorem, a Borel set), cites no work and links to no other site. Its History,
after the line `\\history` (`% history` in the MyST version), is where people are credited and
their works cited; the links to formalisations belong to the note after `% formalisation-note`.
For every entry, in both versions, this script checks that

* cite: works are cited only in the History, in that note, and in the lines of the LaTeX version
  that give the literature of a statement or a proof, such as \\origin{...} and \\source{...};
* sources: those lines are in order (statement_sources.faults): their works are in the
  bibliography, they say what they have to say, and none but \\flawed gives a work "according to"
  another one;
* link: every other link of the text goes to modernmath.com;
* history: the entry has a History, in paragraphs, that cites every work of its \\source lines
  that the sources of no statement of the page name, so that the reader finds them all in the
  Bibliography of the page. The introduction of an area without entries needs none;
* title: the title of a statement says what it is about, and is not a name or a place in a book;
* work: the text speaks of no work, published or not, of no library of formal proofs and of no
  year;
* name: people are named only in the names of mathematical objects. This is a check of the
  words around each surname. An object whose name it takes for a person goes into NAMED
  below, with the reason;
* comma: a list of three or more surnames, in the text or in the History, has the serial comma
  ("Rules for content", 4): "Gao, Jackson, and Seward". Other lists are for the reader to check.
  The lists that msc/tools/mathlib.py writes quote the titles of MSC2020 as they are, and
  are left out.

Entries of PENDING are reported and do not fail the check: those written before 22 December
2026 in pull requests that were open then. Take an entry off the list when it is brought in line.

Usage: python3 latex/tools/house_style.py [ENTRY ...]    # such as 54-general-topology/19-t0-t1-spaces
"""
import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402
import site_map  # noqa: E402
import statement_sources  # noqa: E402
import status  # noqa: E402

PENDING = set()
NOTE = "\n% formalisation-note\n"
HISTORY = {"tex": "\n\\history\n", "myst": "\n% history\n"}
GENERATED = re.compile(r"^% begin mathlib\b.*?^% end mathlib\b", re.S | re.M)   # msc/tools/mathlib.py
SITE = re.compile(r"https?://(?:www\.)?modernmath\.com(?:/|$)")
CITE_TEX = re.compile(r"\\[cC]ite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}")
CITE_MYST = re.compile(r"\{cite(?::[a-z]+)?\}`([^`]*)`")
LINK_TEX = re.compile(r"\\(?:href|url)\{([^}]*)\}")
LINK_MYST = re.compile(r"\]\((\w+:[^)\s]*)\)|<(https?:[^>\s]*)>")
MATHS = re.compile(r"\\\((?:.|\n)*?\\\)|\\\[(?:.|\n)*?\\\]|(?<!\\)\$\$(?:.|\n)*?\$\$|(?<!\\)\$(?:\\.|[^$\\])*\$|"
                   r"\\begin\{(equation|align|gather|multline|tikzcd|array)\*?\}(?:.|\n)*?\\end\{\1\*?\}")
STATEMENT = re.compile(r"\\begin\{(%s|proof)\}(.*?)\\end\{\1\}" % "|".join(site_map.KINDS), re.S)
WORKS_KNOWN = status.bib_types()   # the keys of the bibliography
SILENT = re.compile(r"\\(?:label|uses|proves|illustrates|ref|eqref|includegraphics|input|begin|end)"
                    r"\*?(?:\[[^\]]*\])?\{[^}]*\}")

# Words after a surname that show that it does not name an object: verbs, words that link
# clauses, and what people write or say.
VERBS = """prove proves proved show shows showed shown introduce introduces introduced ask asks asked
observe observes observed note notes noted construct constructs constructed obtain obtains obtained define
defines defined call calls called write writes wrote give gives gave conjecture conjectures conjectured
establish establishes established extend extends extended generalise generalises generalised characterise
characterises characterised use uses used discover discovers discovered study studies studied state states
stated prefer prefers assume assumes treat treats treated develop develops developed find finds found
deduce deduces deduced announce announced answer answered pose posed raise raised strengthen strengthened
improve improved refine refined derive derives derived attribute attributes attributed credit credits
credited denote denotes require requires speak speaks take takes took compute computes computed determine
determines determined describe describes described formulate formulated isolate isolated point points work
works worked begin began remark remarks remarked argue argues argued mention mentions include includes
suggest suggested publish published simplify simplified identify identified classify classified consider
considers considered present presents presented add adds adapt adapts adapted""".split()
LINKING = """in of for with on to by from at as and or who which that whose than but when where while also
independently later earlier first is are was were has had have himself herself himself al et see if so""".split()
WRITINGS = """proof proofs argument arguments paper papers book books article articles monograph thesis
dissertation work works preprint preprints treatment exposition account notes lecture lectures text textbook
survey terminology notation convention conventions definition question questions result results formulation
version approach method observation remark exercise exercises presentation treatise""".split()
WORKS = re.compile(r"\b(?:preprints?|refereed|unpublished|Zenodo|arXiv|papers?|articles?|monographs?|textbooks?|books?|"
                   r"folklore|Mathlib|Tau Ceti|Stacks [Pp]roject|(?i:the|other|many|several|some|most) authors?|"
                   r"(?:the|in) literature|(?:[Ii]n|[Ss]ince|of|until|from|about|around) (?:1[5-9]\d\d|20[0-4]\d))\b(?!\s*·)")
SAID = set(LINKING) | set(WRITINGS)   # after a possessive: "Vaught's conjecture" is a name
AFTER = SAID | set(VERBS)
# Surnames that are also adjectives or names of objects by themselves: a space is Hausdorff.
ADJECTIVES = """Hausdorff Borel Banach Baire Polish Lindelöf Fréchet Hilbert Lie Stone Stein Schur Tychonoff
Suslin Souslin Dedekind Cauchy Haar Lebesgue Radon Hopf Kan Galois Lipschitz Hölder Urysohn Tikhonov Fredholm
Moore Cohen Ramsey Woodin Martin Kac Asplund Gelfand Pontryagin Cantor Whitney Zariski Jordan Kähler Tate Weil
Riesz Fourier Bernoulli Markov Gaussian Boolean Abelian Noetherian Artinian Archimedean Euclidean Cartesian
Bohr Følner Feller Cartan Bishop Rokhlin Effros Fell Mackey Kazhdan Haagerup Cuntz Toeplitz Calkin Turing
Diophantine Sierpiński Ascoli Heine Čech Kolmogorov Schwartz Montel Orlicz Tsirelson Sobolev Hardy Besov
Lorentz Frobenius Morita Laurent Jacobson Dirichlet Skolem Peano Henkin Fraïssé Ehrenfeucht Zermelo Choquet
Steinhaus Vitali Bruhat Zimmer Mal'cev Dixmier Haken Ward Gödel""".split()
# Names of objects that the check of names takes for people, with the reason.
NAMED = {
    "Vaught conjecture": "the name of the conjecture; the word after it is also a verb",
    "Hilbert's 17th problem": "the name of the problem",
    "Fell point": "a point of the spectrum of a C*-algebra; the word after the name is also a verb",
    "Pedersen point": "in the name of a rank of C*-algebras",
    "Stone point": "a point of a Stone space",
    "Cauchy--Schwarz": "the name of the inequality, often without that word",
    "Gauss--Bonnet": "the name of the formula",
    "Gauss–Bonnet": "the same, in the MyST version",
    "Perron's method": "the name of a method for the Dirichlet problem; the word after the name is also one for writings",
    "Euler's method": "the name of a method for differential equations; the word after the name is also one for writings",
    "Euler method": "the same, in the implicit Euler method",
    "Runge--Kutta method": "the name of a class of methods for differential equations",
    "Runge–Kutta method": "the same, in the MyST version",
    "Milne's method": "the name of a linear multistep method",
    "Adams--Moulton method": "the name of a class of linear multistep methods; the word after the name is also one for writings",
    "Adams–Moulton method": "the same, in the MyST version",
    "Gauss method": "the name of an implicit Runge--Kutta method for each number of stages",
    "Gauss, Radau, and Lobatto": "the names of three classes of Runge--Kutta methods",
    "right Ore": "a domain is right Ore",
    "is McDuff": "a factor is McDuff",
    "is Eisenstein": "a polynomial is Eisenstein at a prime number",
    "weakly Lindelöf determined": "the name of a class of Banach spaces",
    "Eberlein and Corson compacta": "the names of two classes of compact spaces",
    "Schrödinger and Dirac operators": "the names of two classes of differential operators",
    "Frattini argument": "the name of a method in group theory; the word after the name also means a proof",
    "Cesàro method": "the name of a method of summability; the word after the name is also one for writings",
    "Cesàro and Abel means": "the names of two kinds of means of a series; the word after the names is also a verb",
    "Low in the Borel hierarchy": "the adjective, which is also the surname of an author",
    "Abel method": "the name of a method of summability; the word after the name is also one for writings",
    "Poisson and Gaussian": "the names of two classes of transition functions",
    "Cover by closed out-neighbourhoods": "the noun, which is also the surname of an author",
    "Bell state": "the name of each of four states of two qubits; the word after the name is also a verb",
    "Werner state": "the name of each member of a family of states of two systems; the word after the name is also a verb",
    "Jacobi method": "the name of an iteration for linear systems; the word after the name is also one for writings",
    "Gauss--Seidel method": "the name of an iteration for linear systems; the word after the name is also one for writings",
    "Gauss–Seidel method": "the same, in the MyST version",
}
OBJECTS = re.compile(r"\b(?:" + "|".join("\u200b*".join(r"\s+" if c == " " else re.escape(c) for c in n)
                                       for n in NAMED) + ")")


def parts(text, version):
    """The text of an entry without its front matter, its History and its note: None where
    it has none."""
    text = re.sub(r"\A---\n.*?\n---\n", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    text, _, note = text.partition(NOTE)
    text, mark, past = text.partition(HISTORY[version])
    return text, past if mark else None, note


def surnames():
    """The surnames of the authors and editors of the bibliography."""
    found = set()
    for path in layout.bibliographies():
        text = path.read_text(encoding="utf-8")
        for m in re.finditer(r"\b(?:author|editor)\s*=\s*[{\"](.*?)[}\"]\s*,?\s*\n", text, re.S):
            for one in re.split(r"\s+and\s+", " ".join(m.group(1).split())):
                if one.startswith("{") or not one.strip():
                    continue
                last = one.split(",")[0] if "," in one else one.split(" ")[-1]
                last = site_map.plain(last).replace("’", "'").strip()
                if len(last) > 2 and last[0].isupper():
                    found.add(last)
    return found - {"Project", "Community", "Authors", "Editors", "Press", "University", "Group", "Rose", "Powers", "First"}


def blank(pattern, text, keep=""):
    """text with each match of pattern replaced by keep and spaces, its lines kept."""
    def one(m):
        size = len(m.group(0))
        body = keep + " " * (size - len(keep)) if size >= len(keep) else " " * size
        return "".join("\n" if c == "\n" else b for c, b in zip(m.group(0), body))
    return pattern.sub(one, text)


def words_of(tex):
    """The words of a LaTeX text, in its places: maths is a middle dot, commands are blank."""
    s = re.sub(r"(?<!\\)%.*", lambda m: " " * len(m.group(0)), tex)
    out, at = [], 0
    for m in site_map.LITERATURE.finditer(s):
        if m.start() >= at:
            end = site_map.balanced(s, m.end())[1]
            out.append(s[at:m.start()] + re.sub(r"[^\n]", " ", s[m.start():end]))
            at = end
    s = "".join(out) + s[at:]
    s = blank(SILENT, blank(MATHS, s, "·"))

    def accent(m):
        letter = site_map.plain(m.group(0))
        return letter + "\u200b" * (len(m.group(0)) - len(letter))
    s = re.sub(r"\{\\[`'^\"~=.vuHcrk]\s*\{?\\?[A-Za-z]\}?\}|\\[`'^\"~=.]\{?\\?[A-Za-z]\}?|\\[vuHcrk]\{\\?[A-Za-z]\}|"
               r"\\(?:o|O|l|L|ss|ae|oe|aa|AA)(?![A-Za-z])(?:\{\})?", accent, s)
    return re.sub(r"\\[A-Za-z]+\*?|[{}~]", lambda m: " " * len(m.group(0)), s)


class Names:
    """The surnames in a text that do not belong to the name of an object."""

    def __init__(self, names):
        self.names = names
        z = "\u200b*"
        name = "(?:" + "|".join(z.join(map(re.escape, n)) for n in sorted(names, key=len, reverse=True)) + ")" + z
        self.chain = re.compile(rf"(?<![\w-])(?:{name})(?:(?:\s*(?:--?-?|–)\s*|\s*[,/]\s+|\s*,?\s+and\s+)(?:{name}))*(?![\w])")
        self.closing = re.compile(rf",\s+(?:{name})\s+(?:and|or)\s+(?:{name})(?![\w])")
        self.last = re.compile(rf"(?<![\w-])(?:{name})$")

    def commas(self, text):
        """The lists "A, B and C" of surnames, without the comma before the last. In "according
        to A, B and C", as in "According to D and A, B and C", the comma may end a clause."""
        for m in self.closing.finditer(text):
            before = self.last.search(text, max(0, m.start() - 60), m.start())
            if before and not re.search(r"\b[Aa]ccording to\s+(?:[^\s,.;]+\s+and\s+)?$",
                                        text[:before.start()][-60:]):
                yield before.start(), text[before.start():m.end()].replace("\u200b", "")

    def credits(self, text):
        for m in self.chain.finditer(text):
            rest = text[m.end():m.end() + 60]
            said = m.group(0).replace("\u200b", "")
            own = re.match(r"(?:'s?|’s?)(?=\W)", rest)
            after = rest[own.end():] if own else rest
            nxt = re.match(r"\s*(?:\([^()]{0,40}\)\s*)?([A-Za-z]+|·|(?:--?-?|–)\w+)?", after).group(1)
            alone = nxt is None
            low = (nxt or "").lower()
            single = re.split(r"\W+", said)[-1]
            before = re.findall(r"[A-Za-z]+", text[max(0, m.start() - 40):m.start()])
            prev = before[-1].lower() if before else ""
            if own and not alone and low not in SAID:
                continue
            if not own and not alone and (nxt == "·" or low not in AFTER):
                continue
            adjective = single in ADJECTIVES or re.search(r"[ei]an$", single)
            if adjective and not own and prev not in ("of", "by", "to", "following", "after", "see") \
                    and low not in VERBS:
                continue
            yield m.start(), " ".join((text[max(0, m.start() - 30):m.end()] + rest[:25]).replace("\u200b", "").split())


def only_names(title, names):
    """Whether a title says no more than who proved a statement, or where."""
    s = re.sub(r"\b(?:Theorems?|Lemmas?|Propositions?|Corollar(?:y|ies)|Definitions?|Examples?|Exercises?|"
               r"Sections?|Chapters?|Parts?|Remarks?|Facts?|Claims?|p|pp|no)\b\.?|[\d.,;:()§–—-]|\b[ivxIVXA-Z]\b", " ", title)
    words = re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)?", s)
    return not words and "$" not in title and bool(title.strip()) or bool(words) and all(
        w in names or w in ("and", "de", "la", "van", "von", "of", "the", "after") for w in words) and "$" not in title


def check(stem, names):
    """[(rule, file, line, words)] for an entry."""
    found = []
    tex_rel, myst_rel = layout.tex_rel(stem), layout.myst_rel(stem)
    tex = (layout.ROOT / tex_rel).read_text(encoding="utf-8")
    myst = (layout.ROOT / myst_rel).read_text(encoding="utf-8")

    def add(rule, rel, text, at, words):
        found.append((rule, rel, text.count("\n", 0, at) + 1, " ".join(words.split())[:150]))
    body, past, _ = parts(tex, "tex")
    lit = re.sub(r"(?<!\\)%.*", lambda m: " " * len(m.group(0)), body)
    spans = [(m.start(), site_map.balanced(lit, m.end())[1], m.group(1))
             for m in site_map.LITERATURE.finditer(lit)]
    for m in STATEMENT.finditer(lit):
        for fault in statement_sources.faults(m.group(1), m.group(2), WORKS_KNOWN):
            add("sources", tex_rel, lit, m.start(), fault)
    given, shown = {}, set()   # the works of \\source lines, and those that the page shows
    for m in CITE_TEX.finditer(lit):
        keys = [k.strip() for k in m.group(1).split(",") if k.strip()]
        line = next((name for a, b, name in spans if a <= m.start() < b), None)
        if line == "source":
            given.update((k, m.start()) for k in keys)
        elif line:
            shown.update(keys)
        else:
            add("cite", tex_rel, lit, m.start(), lit[max(0, m.start() - 50):m.end()])
    for m in LINK_TEX.finditer(lit):
        if not SITE.match(m.group(1)):
            add("link", tex_rel, lit, m.start(), m.group(1))
    m_body, m_past, _ = parts(myst, "myst")
    for m in CITE_MYST.finditer(m_body):
        add("cite", myst_rel, m_body, m.start(), m_body[max(0, m.start() - 50):m.end()])
    for m in LINK_MYST.finditer(m_body):
        address = m.group(1) or m.group(2)
        if not SITE.match(address) and not address.startswith("mailto:"):
            add("link", myst_rel, m_body, m.start(), address)
    seed = layout.is_intro(stem) and not ENTRIES[layout.part_of(stem)]
    if past is None or m_past is None:
        if not seed:
            missing = [rel for rel, p in ((tex_rel, past), (myst_rel, m_past)) if p is None]
            found.append(("history", " and ".join(missing), 0, "no History"))
    else:
        cited = {k.strip() for m in CITE_TEX.finditer(past) for k in m.group(1).split(",")}
        twin = {k.strip() for m in CITE_MYST.finditer(m_past) for k in m.group(1).split(",")}
        for k in sorted(set(given) - shown - cited):
            add("history", tex_rel, lit, given[k], f"{k} is not cited in the History")
        if cited != twin:
            found.append(("history", myst_rel, 0, "the versions of the History cite different works: "
                          + ", ".join(sorted(cited ^ twin))))
        line = tex.count("\n", 0, len(body)) + 2
        if re.search(r"\\(?:begin|section|subsection|label|item|\[)", past) or not past.strip():
            found.append(("history", tex_rel, line, "the History is not in plain paragraphs"))
        for m in LINK_TEX.finditer(past):
            if not SITE.match(m.group(1)):
                found.append(("link", tex_rel, line, m.group(1)))
        for m in LINK_MYST.finditer(m_past):
            if not SITE.match(m.group(1) or m.group(2)):
                found.append(("link", myst_rel, 0, m.group(1) or m.group(2)))
    people = Names(names)
    for m in re.finditer(r"\\begin\{(?:%s)\}(?=\s*\[)" % "|".join(site_map.KINDS), lit):
        title = site_map.optional_arg(lit, m.end())
        if title is not None and only_names(site_map.plain(title).replace("’", "'"), names):
            add("title", tex_rel, lit, m.start(), f"[{title}]")
    text = words_of(body)
    for at, words in people.credits(blank(OBJECTS, text)):
        add("name", tex_rel, text, at, words)
    for m in () if seed else WORKS.finditer(text):   # these introductions point to the list of Mathlib
        words = " ".join(text[max(0, m.start() - 40):m.end() + 25].replace("\u200b", "").split())
        add("work", tex_rel, text, m.start(), words)
    for rel, whole in ((tex_rel, words_of(blank(GENERATED, tex))), (myst_rel, blank(GENERATED, myst))):
        for at, words in people.commas(whole):
            add("comma", rel, whole, at, words)
    front = re.search(r"\A---\n(.*?)\n---\n", myst, re.S)
    if front:
        for _, words in people.credits(blank(OBJECTS, front.group(1))):
            found.append(("name", myst_rel, 1, "description: " + words))
        for m in () if seed else WORKS.finditer(front.group(1)):
            found.append(("work", myst_rel, 1, "description: " + m.group(0)))
    return found


ENTRIES = collections.Counter(layout.part_of(s) for s in layout.stems() if s != layout.FRONT and not layout.is_intro(s))


def main(argv):
    names = surnames()
    stems = [s for s in layout.stems() if s != layout.FRONT]
    unknown = [a for a in argv if a not in stems]
    if unknown:
        sys.exit("no such page: " + ", ".join(unknown))
    bad, pending = collections.Counter(), collections.Counter()
    for stem in argv or stems:
        for rule, rel, line, words in check(stem, names):
            (pending if stem in PENDING else bad)[rule] += 1
            if stem not in PENDING:
                print(f"{rel}:{line}: {rule}: {words}")
    if pending:
        print(f"{sum(pending.values())} findings in {len(PENDING)} pending pages, not counted")
    if bad:
        sys.exit("AGENTS.md, \"People, works and links\" (comma: \"Rules for content\", 4): "
                 + ", ".join(f"{n} {r}" for r, n in bad.most_common()))
    print(f"People, works and links: {len(argv or stems)} pages in line")


if __name__ == "__main__":
    main(sys.argv[1:])
