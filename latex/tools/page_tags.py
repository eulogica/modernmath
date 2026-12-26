"""The tags of the pages, such as 05C35+triangle-removal-lemma.

The tag of a page is its primary MSC2020 code (msc/entries.tsv), a plus sign, and its
*keyword*: the label of its \\section without "sec:", or the keyword that
latex/page-keywords.tsv gives to that label. The introduction of an area has the class of
the area, as in 05-XX+about-combinatorics. The front matter has no such tag.

The keyword names the page. It is unique in the whole encyclopaedia and never changes
(AGENTS.md, "Page tags"). The code only says what the page is about. So a tag is computed,
not stored: work on different pages, done in parallel, never meets in a file. The table of
keywords is for the pages whose label is an abbreviation, a very general word, or not the
subject of the page, as sec:umf; a new page takes a good label instead.

A tag that a page once had goes on naming it. When the primary code of a page changes, or
a page is merged into another, the tag it had is recorded in legacy/page-tags.tsv, one
line each (the former tag, a tab, the label of the page that it names now), and the site
forwards it. Lines are only added there. tags.py check --base finds a tag of the base that
is neither the tag of a page nor recorded, and prints the line to add.

Each page also has a four-character tag in latex/tags, as every label does; its address
forwards to the page's tag.
"""
import re
import subprocess
from pathlib import Path

import layout

FORMER = "legacy/page-tags.tsv"
KEYWORDS = "page-keywords.tsv"  # in latex/
KEYWORD = r"[a-z0-9]+(?:-[a-z0-9]+)*"
TAG = re.compile(rf"(\d\d(?:-XX|[A-Z]\d\d))\+({KEYWORD})")
# The label of a page is that of its \section, the first of its file.
SECTION = re.compile(r"^\\section\b.*?\\label\{([^}]+)\}", re.M | re.S)


def label_in(text):
    """The label of the page with this LaTeX source, or None."""
    m = SECTION.search(text)
    return m.group(1) if m else None


def parse(text):
    """The fields of each line of a table, legacy/page-tags.tsv or latex/page-keywords.tsv."""
    return [tuple(line.split("\t")) for line in text.splitlines()
            if line.strip() and not line.startswith("#")]


def read_keywords(latex_dir=layout.LATEX):
    """(label of a page, its keyword) for each line of latex/page-keywords.tsv."""
    path = Path(latex_dir) / KEYWORDS
    return parse(path.read_text(encoding="utf-8")) if path.exists() else []


def tag_of(code, label, keywords):
    """The tag of the page with this code and label, given the lines of the table of keywords."""
    given = dict(line for line in keywords if len(line) == 2)
    return f"{code}+{given.get(label, label.removeprefix('sec:'))}"


def code_of(stem, codes):
    """The class of a page: its primary code, or that of its area for an introduction."""
    return f"{layout.part_of(stem)[:2]}-XX" if layout.is_intro(stem) else codes[stem]


def address(tag):
    """The path of the page of a tag on the site."""
    return f"/latex/tag/{tag}.html"


def by_stem(latex_dir=layout.LATEX):
    """{stem of a page: (its label, its tag)}, in document order; not for the front matter."""
    latex_dir, codes = Path(latex_dir), layout.primary_codes(latex_dir)
    keywords, out = read_keywords(latex_dir), {}
    for stem in layout.stems(latex_dir):
        if stem != layout.FRONT:
            label = label_in((latex_dir / "entries" / f"{stem}.tex").read_text(encoding="utf-8"))
            if label:
                out[stem] = (label, tag_of(code_of(stem, codes), label, keywords))
    return out


def current(latex_dir=layout.LATEX):
    """{label of a page: its tag}, in document order; not for the front matter."""
    return dict(by_stem(latex_dir).values())


def read_former(root=layout.ROOT):
    """(former tag, label of the page it names now) for each line of legacy/page-tags.tsv."""
    path = Path(root) / FORMER
    return parse(path.read_text(encoding="utf-8")) if path.exists() else []


def forwards(now=None, former=None):
    """{former tag: the tag of the page it names now}. A former tag that is again the tag of
    a page, as when a code changes back, names that page and forwards nowhere."""
    now = current() if now is None else now
    former = read_former() if former is None else former
    tags = set(now.values())
    return {tag: now[label] for tag, label in former if tag not in tags and label in now}


def errors(now=None, former=None):
    """What is wrong with the tags of the pages and with legacy/page-tags.tsv."""
    now = current() if now is None else now
    former = read_former() if former is None else former
    out, holder = [], {}
    for label, tag in now.items():
        if not label.startswith("sec:") or not TAG.fullmatch(tag):
            out.append(f"the label {label} of a page gives no tag: it must be sec: and a keyword of "
                       "small letters, digits and hyphens, as sec:triangle-removal-lemma, and so "
                       f"must a keyword in latex/{KEYWORDS}")
        first = holder.setdefault(tag.partition("+")[2], label)
        if first != label:
            out.append(f"the pages {first} and {label} have the same keyword, {tag.partition('+')[2]}: "
                       f"give the newer page another label, or another keyword in latex/{KEYWORDS}")
    seen = set()
    for line in former:
        if len(line) != 2 or not TAG.fullmatch(line[0]):
            out.append(f"{FORMER}: a line holds a former tag, a tab and the label of a page: "
                       f"{chr(9).join(line)!r}")
            continue
        tag, label = line
        if tag in seen:
            out.append(f"{FORMER}: {tag} has more than one line")
        seen.add(tag)
        if label not in now:
            out.append(f"{FORMER}: {tag} names {label}, which is not the label of a page")
    return out


def keyword_errors(now=None, keywords=None):
    """What is wrong with latex/page-keywords.tsv."""
    now = current() if now is None else now
    keywords = read_keywords() if keywords is None else keywords
    out, seen = [], set()
    for line in keywords:
        if len(line) != 2:
            out.append(f"latex/{KEYWORDS}: a line holds the label of a page, a tab and its keyword: "
                       f"{chr(9).join(line)!r}")
            continue
        if line[0] in seen:
            out.append(f"latex/{KEYWORDS}: {line[0]} has more than one line")
        seen.add(line[0])
        if line[0] not in now:
            out.append(f"latex/{KEYWORDS}: {line[0]} is not the label of a page")
    return out


def lost(old, old_former, now, former):
    """What breaks the rule that a tag of a page names it for ever, given the tags of the
    pages (label -> tag) and the lines of legacy/page-tags.tsv at the base and now."""
    out = []
    recorded = {line[0] for line in former}
    # A line may be changed only when the page it names was itself merged into another.
    kept = dict(line for line in former if len(line) == 2)
    for tag, label in old_former:
        if tag not in recorded:
            out.append(f"{FORMER}: the line of {tag} was dropped; put it back")
        elif kept.get(tag) != label and label in now:
            out.append(f"{FORMER}: {tag} named {label}, which is still a page; put its line back")
    tags = set(now.values())
    for label, tag in old.items():
        if tag in tags or tag in recorded:
            continue
        keyword = tag.partition("+")[2]
        if label in now and now[label].partition("+")[2] != keyword:
            out.append(f"the tag {tag} is now {now[label]}, but the keyword of a page never changes: "
                       f"give {label} the keyword {keyword} again (latex/{KEYWORDS})")
        elif label in now:
            out.append(f"the tag {tag} is now {now[label]}, as the code of the page changed: "
                       f"add this line, with its tab, to {FORMER}:\n{tag}\t{label}")
        else:
            out.append(f"no page has the tag {tag} any more: keep the label {label} of the page, or, "
                       f"if the page was merged into another, add a line to {FORMER}: {tag}, a tab "
                       "and the label of the page that holds it now")
    return out


def at(rev, root=layout.ROOT):
    """(the tags of the pages, the lines of legacy/page-tags.tsv) at the commit rev. Both are
    empty before latex/page-keywords.tsv, which came with these tags: none was published."""
    def git(*args, **more):
        return subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True, **more).stdout
    blobs = {}
    table = f"latex/{KEYWORDS}"
    for line in git("ls-tree", "-r", rev, "--", "latex/entries", layout.CODES, FORMER,
                    table).decode().splitlines():
        meta, path = line.split("\t", 1)
        blobs[path] = meta.split()[2]
    if table not in blobs:
        return {}, []
    out, texts, i = git("cat-file", "--batch", input="".join(f"{b}\n" for b in blobs.values()).encode()), {}, 0
    for path in blobs:  # "<id> blob <size>\n<contents>\n" for each, in the same order
        end = out.index(b"\n", i)
        size = int(out[i:end].split()[2])
        texts[path] = out[end + 1:end + 1 + size].decode("utf-8")
        i = end + size + 2
    codes = layout.read_codes(texts.get(layout.CODES, ""))
    keywords, found = parse(texts[table]), {}
    for path, text in texts.items():
        stem = path.removeprefix("latex/entries/").removesuffix(".tex")
        if "/" in stem and (stem in codes or layout.is_intro(stem)) and label_in(text):
            found[label_in(text)] = tag_of(code_of(stem, codes), label_in(text), keywords)
    return found, parse(texts.get(FORMER, ""))
