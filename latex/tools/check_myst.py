#!/usr/bin/env python3
r"""Find LaTeX that stands outside formulas in the MyST pages, where readers would see it, text after
a list that MyST shows as part of the list, and line breaks that take a part of the next line.

MyST typesets LaTeX in formulas only. Elsewhere it shows a command as it is written, and it
drops the backslash before a punctuation mark, so that Fr\'ed\'eric becomes Fr'ed'eric.
check_site.py reads the built site, at the end of a build of more than an hour, and cannot
recognise what has lost its backslash. This check reads the sources, in a few seconds, at the
start of the build. In the text, the titles, the captions, the alternative texts and the front
matter of the pages it finds

* reference: \ref, \eqref, \cref, \cite..., \label;
* accent: accents and letters written as commands, such as \'e, \v{C}, \u{\i}, \o, \ss;
* display: \[...\], \(...\), and environments that MyST does not read as formulas;
* formula: a $ or $$ without its partner, and _{ or ^{ outside formulas;
* label: the label of a display that comes straight after a line of text, which MyST shows
  as text: it needs a blank line before the display;
* command: any other command, \, and \; among them.

It also compares the pages with their LaTeX versions and finds

* list: text that follows a list in LaTeX, but stands in its last item on the MyST page. MyST
  takes a line straight after a list, or an indented one, as a part of the last item, so that the
  conclusion of a theorem becomes a part of its last condition.

In the formulas of both versions it finds what the LaTeX site reads as a part of the line break before
it. plasTeX leaves out the spaces, the ends of lines and the comments after \\, so that this can also
be what begins the next line:

* bracket: a [ after \\ that holds no length, as in \\[e,c]. MathJax shows "Bracket argument to \\
  must be a dimension" in place of the whole formula. pdfLaTeX does not complain, nor does a test of
  the formulas in the sources, where the bracket still stands in a line of its own. {}[e,c] is safe;
* star: a * after \\ and a space, a comment or the end of the line. \\* is a line break too, and so
  the * vanishes, without a message. {}* is safe.

It splits a page into blocks, and a block into text, formulas and code, by the rules of mystmd
(markdown-it with its plugins), because these rules decide what is a formula:

* \begin{equation*} and the other environments of ENVIRONMENTS are formulas by themselves, with no
  $$ around them, also straight after a line of text;
* for the same reason a display straight after a line of text is cut if one of its lines begins
  with one of them, such as \begin{pmatrix}: MyST takes the matrix out of the paragraph and leaves
  the two $$. A line that opens a list ("- b"), a heading ("=" alone) or another block cuts it in
  the same way. A display after a blank line is safe from this, but a blank line inside it ends it.

Usage: python3 latex/tools/check_myst.py [PAGE ...]    # such as 54-general-topology/19-t0-t1-spaces
"""
import collections
import re
import sys
from pathlib import Path

MYST = Path(__file__).resolve().parents[2] / "myst"
LATEX = MYST.parent / "latex" / "entries"

# The environments that MyST reads as formulas without $$ (markdown-it-amsmath).
ENVIRONMENTS = ("equation", "multline", "gather", "align", "alignat", "flalign", "matrix", "pmatrix",
                "bmatrix", "Bmatrix", "vmatrix", "Vmatrix", "eqnarray")
ENVIRONMENT = re.compile(r"\\begin\{((?:%s)\*?)\}" % "|".join(ENVIRONMENTS))
LABELLED = re.compile(r"\$\$\s*\([^)$]+\)$")   # the last line of a display with a label
# Directives whose body is not MyST, and those whose argument is not text.
LITERAL = {"code", "code-block", "code-cell", "sourcecode", "math", "raw", "toctree", "bibliography",
           "mermaid", "iframe", "image", "include", "literalinclude", "embed", "anywidget"}
ADDRESS = LITERAL | {"figure"}
SHOWN_OPTIONS = {"alt", "title", "caption"}
DIRECTIVE = re.compile(r"\{\s*([^}\s]+)[^}]*\}\s*(.*)")
OPTION = re.compile(r":([\w-]+):(.*)")
FENCE = re.compile(r"(:{3,}|~{3,}|`{3,}(?=[^`]*$))(.*)")
ITEM = re.compile(r"(?:[-+*]|(\d{1,9})[.)])(?= |$)")
DEFINITION = re.compile(r"[:~] +(?=\S)")
UNDERLINE = re.compile(r"=+|-+")
REFERENCE = re.compile(r"\[[^\]]+\]:\s*\S+(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?")
HTML_BLOCKS = """address article aside base basefont blockquote body caption center col colgroup dd details
dialog dir div dl dt fieldset figcaption figure footer form frame frameset h1 h2 h3 h4 h5 h6 head header hr
html iframe legend li link main menu menuitem nav noframes ol optgroup option p param section source summary
table tbody td tfoot th thead title tr track ul""".split()
TAG = (r"<(?:[A-Za-z][\w-]*(?:\s+[A-Za-z_:][\w:.-]*(?:\s*=\s*(?:[^\s\"'=<>`]+|'[^']*'|\"[^\"]*\"))?)*\s*/?"
       r"|/[A-Za-z][\w-]*\s*)>")
# The lines that end the paragraph before them, by what they open. Tables and lists have conditions
# of their own (Page.opens).
OPENS = re.compile(r"""
    (?P<fence>:{3,}|~{3,}|`{3,}[^`]*$)
  | (?P<comment>%%)
  | (?P<quotation>>)
  | (?P<break>\+(?:\ *\+){2,})
  | (?P<target>\([\w|@<>*./+:-]{1,100}\)=$)
  | (?P<rule>([-*_])(?:\ *\7){2,}$)
  | (?P<heading>\#{1,6}(?:\ |$))
  | (?P<footnote>\[\^[^\s\]]+\]:)
  | (?P<html><(?:(?i:script|pre|style|textarea)(?=[\s>]|$)|!--|\?|![A-Z]|!\[CDATA\[|/?(?i:%s)(?=\s|/?>|$)))
""" % "|".join(HTML_BLOCKS), re.X)
NAMES = {"fence": "a directive or code", "comment": "a comment", "quotation": "a quotation",
         "break": "a break", "target": "the label of a section", "rule": "a line across the page",
         "heading": "a heading", "footnote": "a footnote", "html": "HTML"}

# The parts of a text that MyST does not show as they are written.
SPECIAL = re.compile(r"[\\$`{<\]]")
ROLE = re.compile(r"\{\s*([^}]+?)\s*\}(`+)(?!`)(.+?)(?<!`)\2(?!`)", re.S)
HTML = re.compile(TAG + r"|<!--.*?-->|<[A-Za-z][\w+.-]{1,31}:[^<>\s]*>", re.S)
ADDRESS_OF_LINK = re.compile(r"\]\(\s*(?:<[^<>\n]*>|(?:[^\s()\\]|\\.|\([^\s()]*\))*)"
                             r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^()]*\)))?\s*\)")
MARKS = "'`\"^~=.[](),;/-"   # the marks that follow the backslash in a command that FAULT knows
DISPLAY = "\ufffc"   # stands for the end of a display
FAULT = re.compile(r"""
    (?P<reference>\\(?:[Cc]ite[A-Za-z]*|(?:eq|c|C|auto|page|cpage|name|Name|v|V)?ref|label|tag)(?![A-Za-z]))
  | (?P<accent>\\(?:['`"^~=.]|[uvHtcdbkr](?![A-Za-z])\s*)(?:\{\\?[^\W\d_]+\}|\{?\\?[^\W\d_])
      | \\(?:[oOlLij]|ss|SS|ae|AE|oe|OE|aa|AA|dh|DH|th|TH|dj|DJ|ng|NG)(?![A-Za-z]))
  | (?P<display>\\[\[\]()] | \\(?:begin|end)(?![A-Za-z]))
  | (?P<command>\\[A-Za-z]+ | \\[,;/] | (?<=[A-Za-z])\\-(?=[A-Za-z]))
  | (?P<formula>\$ | [_^]\{)
  | (?P<label>\ufffc[ ]*\([\w.:]+-[\w.:-]+\)[ ]*$)
""", re.X | re.M)
# A line break in a formula, with a star or a bracket that is read as a part of it. The lengths that are
# allowed in the bracket are those that MathJax knows, and \jot, which it does not know.
BREAK = re.compile(r"""
    \\\\ (?: (?:\s | %[^\n]*\n)+ (?P<star>\*)
          | \*? (?:\s | %[^\n]*\n)*
            (?P<bracket>\[) (?! \s* [-+]? \s* (?: (?:\d+(?:[.,]\d*)?|[.,]\d+) \s* (?:pt|em|ex|mu|px|mm|cm|in|pc)
                                          | [\d.,]* \s* \\jot) \s* \] ) )
  | \\. | %[^\n]*
""", re.X | re.S)
# The formulas of a LaTeX file, and the comments, commands and verbatim text that could be taken for one.
FORMULA = re.compile(r"""
    % [^\n]*
  | \\begin\{(verbatim|lstlisting|comment)(\*?)\} .*? \\end\{\1\2\}
  | \\verb(?![A-Za-z])\*?(.) .*? \3
  | (?P<formula> \\\[ (?:[^\\] | \\[^\]])* \\\]
      | \\\( (?:[^\\] | \\[^)])* \\\)
      | \$\$ (?:[^$\\] | \\. | \$(?!\$))* \$\$
      | \$ (?:[^$\\] | \\.)+ \$
      | \\begin\{((?:equation|align|alignat|gather|multline|flalign|eqnarray|displaymath|math)\*?)\} .*?
        \\end\{\5\} )
  | \\.
""", re.X | re.S)
ADVICE = {
    "reference": "write {prf:ref}`thm-a`, [](#sec-a), {eq}`eq-a` or {cite:p}`Key` (AGENTS.md, \"MyST version\")",
    "accent": "write the letter itself, such as é or Č",
    "display": "MyST reads formulas between $...$ or $$...$$",
    "command": "MyST shows commands outside formulas as they are written",
    "formula": "a $ without its partner in this paragraph, or a part of a formula outside one",
    "label": "MyST shows this label as text: leave a blank line before the display",
    "list": "in LaTeX this text follows the list, and MyST shows it as part of the last item: leave a blank "
            "line before it, and do not indent it",
    "bracket": "the LaTeX site reads the bracket after \\\\ as a length, and shows an error in place of the "
               "formula: write {}[ (a length is a number with a unit, such as \\\\[2pt])",
    "star": "the LaTeX site reads the * after \\\\ as a part of the line break, and leaves it out: write {}*",
}

# The parts of a LaTeX file that matter for the words of a page and for its lists.
SOURCE = re.compile(r"""
    (?P<skip>(?<!\\)%[^\n]* | \\\[.*?\\\] | \\\(.*?\\\) | \$\$.*?\$\$ | \$(?:\\.|[^$\\])*\$
      | \\begin\{((?:equation|align|alignat|gather|multline|flalign|eqnarray|displaymath|tikzcd|tikzpicture)\*?)\}
        .*?\\end\{\2\}
      | (?:\b[A-Z][a-z]+(?:~|\ ))?\\(?:eq|[cC]|auto|page|name)?ref\*?\{[^}]*\}
      | \\(?:label|uses|[a-zA-Z]*cite[a-zA-Z]*|source|origin|earliest|othername|othermeaning|otherhypotheses|flawed)\*?(?:\[[^\]]*\])*\{[^}]*\})
  | (?P<open>\\begin\{(?:enumerate|itemize)\}(?:\[[^\]]*\])?)
  | (?P<close>\\end\{(?:enumerate|itemize)\})
  | (?P<item>\\item(?![A-Za-z])(?:\[[^\]]*\])?)
  | (?P<block>\\(?:begin|end)\{[^}]*\}(?:\[[^\]]*\])? | \\(?:sub)*section\*?)
  | (?P<command>\\(?:[A-Za-z]+\*?|.))
  | (?P<word>[^\W_]+)
""", re.X | re.S)
WORD = re.compile(r"[^\W_]+")

# A piece of text: its first line, what ended it before its paragraph did (the line and its name),
# whether it follows the block before it with no blank line, where MyST typesets no formulas, the
# reason, and in how many lists it stands, one inside the other.
Piece = collections.namedtuple("Piece", "line text cut follows plain depth", defaults=(None, False, "", 0))


class Page:
    """The pieces of text of a page or of the body of a directive, by the rules of mystmd for blocks,
    and the formulas that are blocks, each with its first line. A method that reads a block returns the
    line after it."""

    def __init__(self, lines, first, pieces, formulas, follows=False, depth=0):
        self.lines = [line.expandtabs(4).rstrip() for line in lines]
        self.text = [line.strip() for line in self.lines]
        self.column = [len(line) - len(text) for line, text in zip(self.lines, self.text)]
        self.first, self.pieces, self.formulas, self.follows, self.depth = first, pieces, formulas, follows, depth
        self.definitions = 0   # how many definitions of a definition list are open
        self.blocks(0, len(lines), 0)

    def add(self, i, text, cut=None, plain=""):
        follows = bool(self.text[i - 1]) if i else self.follows
        self.pieces.append(Piece(self.first + i, text, cut, follows, plain, self.depth))

    def formula(self, i, end):
        """Keep the lines from i on, up to the line end, as a formula."""
        self.formulas.append((self.first + i, "\n".join(self.text[i:end])))
        return end

    def blocks(self, i, end, indent):
        """The blocks from line i on that are indented by indent or more: the content of a list item,
        or the whole page."""
        while i < end and (not self.text[i] or self.column[i] >= indent):
            i = self.block(i, end, indent) if self.text[i] else i + 1
        return i

    def block(self, i, end, indent):
        text = self.text[i]
        if self.table(i, end, indent):
            return self.rows(i, end, indent)
        if self.column[i] - indent >= 4:
            k = i
            while k < end and (not self.text[k] or self.column[k] - indent >= 4):
                k += 1
            self.add(i, "\n".join(self.text[i:k]), plain="a line indented by four spaces or more is code")
            return k
        if m := FENCE.match(text):
            return self.fence(i, end, indent, *m.groups())
        if text.startswith("$$") and (k := self.display(i, end)):
            return self.formula(i, k)
        if (m := ENVIRONMENT.match(text)) and (k := self.environment(i, m.group(1))):
            return self.formula(i, k)
        opens = OPENS.match(text)
        kind = opens.lastgroup if opens else ""
        if kind in ("comment", "break", "target", "rule"):
            return i + 1
        if kind == "heading":
            self.add(i, " " * opens.end() + text[opens.end():])
            return i + 1
        if kind == "quotation":
            k = i
            while k < end and self.text[k]:
                if self.text[k][0] != ">" and self.opens(k, end, indent, paragraph=False):
                    break
                k += 1
            lines = [re.sub(r"^> ?", "", line) for line in self.text[i:k]]
            Page(lines, self.first + i, self.pieces, self.formulas, i > 0 and bool(self.text[i - 1]), self.depth)
            return k
        if kind == "footnote":
            self.text[i], self.column[i] = text[opens.end():].lstrip(), indent + 4
            return self.blocks(i, end, indent + 4)
        if m := ITEM.match(text):
            content = text[m.end():].lstrip()
            gap = len(text) - m.end() - len(content)
            inner = self.column[i] + m.end() + (gap if content and gap <= 4 else 1)
            self.text[i], self.column[i] = content, self.column[i] + m.end() + gap
            if not content and i + 1 < end and not self.text[i + 1]:
                return i + 2
            self.depth += 1
            k = self.blocks(i, end, inner)
            self.depth -= 1
            return k
        if REFERENCE.fullmatch(text):
            return i + 1
        if kind == "html" or re.fullmatch(TAG, text):
            return self.html(i, end, indent)
        return self.paragraph(i, end, indent)

    def opens(self, i, end, indent, paragraph=True):
        """What line i opens, if it ends the paragraph (or else the quotation or table) before it."""
        text, deep = self.text[i], self.column[i] - indent
        if deep >= 4:
            return None
        if paragraph and self.table(i, end, indent):
            return "a table"
        if (m := ENVIRONMENT.match(text)) and self.environment(i, m.group(1)):
            return "a formula of its own"
        if m := OPENS.match(text):
            return NAMES[m.lastgroup]
        m = ITEM.match(text)
        if m and (deep < 0 or not paragraph or m.group(1) in (None, "1") and text[m.end():]):
            return "an item of a list"
        return "a definition" if self.definitions and DEFINITION.match(text) else None

    def paragraph(self, i, end, indent):
        """A paragraph, a heading underlined with = or -, or a term with its definitions."""
        k, cut = i + 1, None
        while k < end and self.text[k]:
            if self.column[k] - indent < 4:
                if self.column[k] >= indent and UNDERLINE.fullmatch(self.text[k]):
                    self.add(i, "\n".join(self.text[i:k]), (self.first + k, "the underline of a heading"))
                    return k + 1
                cut = self.opens(k, end, indent)
                if cut:
                    break
            k += 1
        d = i + 1 if i + 1 < end and self.text[i + 1] else i + 2
        if d < end and self.column[d] >= indent and DEFINITION.match(self.text[d]):
            self.add(i, self.text[i], (self.first + d, "a definition"))
            self.definitions += 1
            while d < end and self.column[d] >= indent and (m := DEFINITION.match(self.text[d])):
                inner = self.column[d] + 2
                self.text[d], self.column[d] = self.text[d][m.end():], self.column[d] + m.end()
                d = self.blocks(d, end, inner)
            self.definitions -= 1
            return d
        self.add(i, "\n".join(self.text[i:k]), cut and (self.first + k, cut))
        return k

    def display(self, i, end):
        """The line after the display that $$ opens on line i, or None if nothing closes it."""
        text = self.text[i]
        if len(text) > 3 and (text.endswith("$$") or LABELLED.search(text)):
            return i + 1
        for k in range(i + 1, end):
            if self.text[k].endswith("$$") or LABELLED.search(self.text[k]):
                return k + 1
            if not self.text[k]:
                return None
        return None

    def environment(self, i, name):
        """The line after the \\end{name} that closes the environment of line i, or None."""
        close = "\\end{%s}" % name
        return next((k + 1 for k in range(i, len(self.text)) if close in self.text[k]), None)

    def fence(self, i, end, indent, fence, info):
        """A directive or code between fences."""
        k, after = i + 1, None
        while k < end and (not self.text[k] or self.column[k] >= indent):
            if (len(self.text[k]) >= len(fence) and self.text[k].strip(fence[0]) == ""
                    and self.column[k] - indent < 4):
                after = k + 1
                break
            k += 1
        after = after or k
        m = DIRECTIVE.match(info.strip())
        if not m:
            if fence[0] == ":":
                body = "\n".join(["", *self.text[i + 1:k]])
                self.add(i, body, plain="::: without the name of a directive opens code")
            return after
        name, argument = m.groups()
        if name == "math":
            self.formula(i + 1, k)
        if name not in ADDRESS and argument:
            self.add(i, argument)
        start = i + 1
        if start < k and self.text[start] == "---":   # options in YAML
            start = next((n + 1 for n in range(start + 1, k) if self.text[n] == "---"), k)
        while start < k and (m := OPTION.match(self.text[start])):
            if m.group(1) in SHOWN_OPTIONS:
                self.add(start, m.group(2), plain=f"the option :{m.group(1)}: is plain text")
            start += 1
        if name not in LITERAL and start < k:
            Page([line[min(self.column[i], len(line) - len(line.lstrip())):] for line in self.lines[start:k]],
                 self.first + start, self.pieces, self.formulas, depth=self.depth)
        return after

    def html(self, i, end, indent):
        """A block of HTML, to a blank line or, for a comment, a script and the like, to its end."""
        text = self.text[i]
        m = re.match(r"<(?:(script|pre|style|textarea)\b|!--|\?|!\[CDATA\[|!)", text, re.I)
        close = m and (f"</{m.group(1).lower()}>" if m.group(1) else
                       {"<!--": "-->", "<?": "?>", "<![CDATA[": "]]>", "<!": ">"}[m.group(0)])
        k = i
        while k < end and (not self.text[k] or self.column[k] >= indent):
            if close and close in self.text[k].lower():
                return k + 1
            if not close and not self.text[k]:
                break
            k += 1
        if not close:
            words = re.sub(r"<[^>]*>", lambda m: re.sub(r"[^\n]", " ", m.group(0)), "\n".join(self.text[i:k]))
            self.add(i, words, plain="MyST reads no formulas in HTML")
        return max(k, i + 1)

    def table(self, i, end, indent):
        """The number of columns of the table that line i opens, or 0."""
        if i + 1 >= end or "|" not in self.text[i] or not re.fullmatch(r"(?:[|:]|-[-|:])[-|: ]+", self.text[i + 1]):
            return 0
        if not 0 <= self.column[i + 1] - indent < 4 or self.column[i] - indent >= 4:
            return 0
        rule = self.text[i + 1].strip("|").split("|")
        good = all(re.fullmatch(r"\s*:?-+:?\s*", cell) for cell in rule)
        return len(rule) if good and len(rule) == len(cells(self.text[i])) else 0

    def rows(self, i, end, indent):
        columns = self.table(i, end, indent)
        k = i
        while k < end and self.text[k] and 0 <= self.column[k] - indent < 4:
            if k > i + 1 and self.opens(k, end, indent, paragraph=False):
                break
            for cell in cells(self.text[k])[:columns] if k != i + 1 else ():
                self.add(k, cell)
            k += 1
        return k


def cells(row):
    """The cells of a row of a table: a | in a formula divides them too, unless it is written \\|."""
    found = [cell.replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", row)]
    return found[not found[0]:len(found) - (not found[-1])]


def closing(text, at, mark):
    """The place after the mark, $ or $$, that closes a formula whose content begins at at, or 0."""
    k = text.find("$", at)
    while k >= 0:
        back = k
        while back > 0 and text[back - 1] == "\\":
            back -= 1
        if (k - back) % 2 == 0 and text.startswith(mark, k):
            return k + len(mark) if k > at else 0
        k = text.find("$", k + 1)
    return 0


def blank(text):
    return re.sub(r"[^\n]", " ", text)


def shown(text, formulas=None):
    """The text of a piece, with spaces for its formulas, its code, its tags, the names of its roles,
    the addresses of its links and the marks that are escaped. A $ that remains opens no formula. The
    formulas go to the list formulas, each with its place in the text."""
    out, at, brackets = [], 0, 0
    while m := SPECIAL.search(text, at):
        k, c = m.start(), m.group(0)
        out.append(text[at:k])
        brackets += out[-1].count("[")
        to, instead = k + 1, c
        if c == "\\":
            follows = text[k + 1:k + 2]
            if follows == "\\":
                to, instead = k + 2, " \\"
            elif follows and not follows.isalnum() and not follows.isspace():
                to = k + 2
                instead = c + follows if follows in MARKS else "  "
        elif c == "$":
            mark = "$$" if text.startswith("$$", k) else "$"
            if end := closing(text, k + len(mark), mark):
                to, instead = end, blank(text[k:end - 1]) + (DISPLAY if mark == "$$" else " ")
                if formulas is not None:
                    formulas.append((k, text[k:end]))
        elif c == "`":
            run = re.compile(r"`+").match(text, k).group(0)
            to, instead = k + len(run), run
            if end := re.compile(r"(?<!`)" + run + r"(?!`)").search(text, to):
                to, instead = end.end(), blank(text[k:end.end()])
        elif c == "{" and (role := ROLE.match(text, k)) and text[k - 1:k] != "\\":
            to, instead = role.end(), blank(role.group(0))
            if role.group(1).split()[0] not in ("math", "code", "raw"):   # the words of a reference are text
                a, b = role.start(3) - k, role.end(3) - k
                instead = instead[:a] + role.group(3) + instead[b:]
            elif formulas is not None and role.group(1) == "math":
                formulas.append((k, role.group(0)))
        elif c == "<" and (tag := HTML.match(text, k)):
            to, instead = tag.end(), blank(tag.group(0))
        elif c == "]" and brackets:
            brackets -= 1
            if link := ADDRESS_OF_LINK.match(text, k):
                to, instead = link.end(), blank(link.group(0))
        out.append(instead)
        at = to
    return "".join(out) + text[at:]


def pieces(text, formulas):
    """The pieces of text of a page, its front matter first. The formulas that are blocks go to the list
    formulas, each with its first line."""
    found = []
    lines = text.split("\n")
    first = 0
    if lines[0].rstrip() == "---" and "---" in (rest := [line.rstrip() for line in lines[1:]]):
        first = rest.index("---") + 2
        found += [Piece(n, line.replace('\\"', "  "), plain="the front matter is plain text")
                  for n, line in enumerate(lines[1:first - 1], 2)]
    Page(lines[first:], first + 1, found, formulas)
    return found


def tex_formulas(source):
    """The formulas of a LaTeX file, each with its first line."""
    return [(source.count("\n", 0, m.start()) + 1, m.group(0))
            for m in FORMULA.finditer(source) if m.group("formula") and "\\\\" in m.group(0)]


def line_breaks(formulas):
    """The line breaks that take a bracket or a star from what follows them, as faults() gives them."""
    found = []
    for line, formula in formulas:
        for m in BREAK.finditer(formula) if "\\\\" in formula else ():
            if kind := m.lastgroup:
                at = m.start(kind)
                words = " ".join(formula[max(0, m.start() - 30):at + 40].split())
                found.append((line + formula.count("\n", 0, at), kind, words, ADVICE[kind]))
    return found


def faults(text):
    """[(line, kind, words, advice)] for the LaTeX outside formulas in the text of a page, and for the
    line breaks in its formulas."""
    found, formulas = [], []
    broken = False   # whether a formula was cut just before: its other half is not a new fault
    for piece in pieces(text, formulas):
        broken = broken and piece.follows
        inside = []
        seen = piece.text if piece.plain else shown(piece.text, inside)
        formulas += [(piece.line + piece.text.count("\n", 0, at), formula) for at, formula in inside]
        for m in FAULT.finditer(seen) if "\\" in seen or "$" in seen or "{" in seen or DISPLAY in seen else ():
            kind, dollar = m.lastgroup, m.group(0) == "$"
            if dollar and broken:
                break
            line = piece.line + seen.count("\n", 0, m.start())
            words = " ".join(piece.text[max(0, m.start() - 30):m.end() + 40].split())
            advice = ADVICE[kind]
            if piece.plain:
                advice = piece.plain + (": " + advice if kind == "accent" else "")
            elif dollar and piece.cut:
                advice = (f"MyST reads line {piece.cut[0]} as {piece.cut[1]}, which cuts the formula: leave a blank "
                          "line before the $$, or begin that line with something else")
            found.append((line, kind, words, advice))
            if dollar:   # what follows it is a formula, or half of one
                broken = not piece.plain
                break
    return sorted(found + line_breaks(formulas), key=lambda fault: fault[0])


def after_lists(source):
    """[(before, after, depth)] for each text of a LaTeX file that follows a list: the last words before
    the end of the list, the first words after it, and in how many lists the text stands. Formulas,
    references and citations have no words here."""
    words, ends, depth = [], [], 0   # ends: after how many words a list ends, and what depth is then
    for m in SOURCE.finditer(source):
        kind = m.lastgroup
        if kind == "word":
            words.append(m.group(0).lower())
        elif kind in ("open", "close", "item", "block"):
            depth += (kind == "open") - (kind == "close")
            if ends and ends[-1][0] == len(words):   # no text came after that list
                ends.pop()
            if kind == "close":
                ends.append((len(words), depth))
    return [(words[max(0, n - 6):n], words[n:n + 8], deep) for n, deep in ends if n < len(words)]


def in_lists(text, source):
    """The texts that follow a list in the LaTeX file and stand in its last item on the MyST page, as
    faults() gives them, and the words around the texts that are not found on the page."""
    after = after_lists(source)
    if not after:
        return [], []
    words = []   # the words of the page, each with its line and the number of the lists around it
    for piece in pieces(text, []):
        seen = shown(ROLE.sub(lambda m: blank(m.group(0)), piece.text))
        words += [(m.group(0).lower(), piece.line + seen.count("\n", 0, m.start()), piece.depth)
                  for m in WORD.finditer(seen)]
    places = collections.defaultdict(list)
    for n, word in enumerate(words):
        places[word[0]].append(n)

    def at(before, after):
        """The places on the page where the words after come straight after the words before."""
        both, b = before + after, len(before)
        return [n for n in places[after[0]]
                if n >= b and [word[0] for word in words[n - b:n - b + len(both)]] == both]

    found, missing = [], []
    for before, start, depth in after:
        # Where the two versions differ in a word, fewer words around the place do, but at least four.
        for b, a in (6, 8), (3, 8), (6, 3), (0, 8), (3, 2), (6, 1):
            tail, head = before[max(0, len(before) - b):], start[:a]
            here = at(tail, head) if len(tail) + len(head) >= 4 else []
            if here:
                break
        if not here:
            missing.append(" ".join([*before, "|", *start]))
        elif all(words[n][2] > depth for n in here):
            found.append((words[here[0]][1], "list", " ".join(start), ADVICE["list"]))
    return found, missing


def main(argv):
    pages = ([MYST / f"{page}.md" for page in argv] if argv else
             [path for path in sorted([*MYST.glob("*.md"), *MYST.glob("[0-9]*/*.md")])])
    if missing := [path.relative_to(MYST) for path in pages if not path.is_file()]:
        sys.exit("no such page: " + ", ".join(map(str, missing)))
    count = collections.Counter()

    def report(name, found):
        for line, kind, words, advice in found:
            print(f"{name}:{line}: {kind}: …{words}…: {advice}")
            count[kind] += 1

    sources = [] if argv else sorted(LATEX.rglob("*.tex"))
    for path in pages:
        name, text = f"myst/{path.relative_to(MYST).as_posix()}", path.read_text(encoding="utf-8")
        found, missing = faults(text), []
        source = LATEX / path.parent.name / ("00-about.tex" if path.name == "index.md" else f"{path.stem}.tex")
        if path.parent != MYST and source.is_file():
            moved, missing = in_lists(text, source.read_text(encoding="utf-8"))
            found += moved
            sources += [source] if argv else []
        report(name, found)
        for words in missing:   # no fault by itself: the two versions differ in a word there
            print(f"{name}: not compared: the text after a list in LaTeX, …{words}…, is not on the page")
    for path in sources:
        report(f"latex/entries/{path.relative_to(LATEX).as_posix()}",
               line_breaks(tex_formulas(path.read_text(encoding="utf-8"))))
    if count:
        sys.exit("Faults in the pages (latex/tools/check_myst.py): "
                 + ", ".join(f"{n} {kind}" for kind, n in count.most_common()))
    print(f"No LaTeX outside formulas, and no text drawn into a list, on the {len(pages)} MyST pages; no line "
          f"break that takes a part of the next line there or in the {len(sources)} LaTeX files")


if __name__ == "__main__":
    main(sys.argv[1:])
