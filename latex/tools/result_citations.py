"""Located external results shared by the proof trees and the graph export."""
import re

import site_map
import statement_sources

# A number, letter or Roman numeral identifies the result. Some works have
# an unnumbered theorem located by page, e.g. "Theorem, p. 205".
RESULT = re.compile(r"\b(?:Theorems?|Lemmas?|Propositions?|Corollar(?:y|ies)|Facts?|Claims?)\b"
                    r"(?:\s+\(?(?:\d|[A-Z]\b|[IVXLCDM]+\b)|,\s*pp?\.\s*\d)")
POINTER = re.compile(r"see also|compare|\bcf\.|fuller|for (?:a|another) (?:different|second)|"
                     r"history|in contrast|unlike", re.I)
# The full stop in "cf." belongs to the pointer, not to a preceding sentence.
SENTENCE = re.compile(r"(?<!\bcf)\.\s+", re.I)


def result_cites(text):
    """Return (key, plain locator) pairs from explicit source fields only."""
    out = []
    for kind, line in statement_sources.lines(text):
        if kind != "source":
            continue
        for item in statement_sources.items(line):
            for m in statement_sources.CITE.finditer(item):
                key = m.group(2).strip()
                if not key or "," in key or not m.group(1):
                    continue  # one locator cannot be attributed to several works
                before = SENTENCE.split(item[:m.start()].replace("~", " "))[-1]
                loc = site_map.locator(m.group(1))
                if RESULT.search(loc) and not POINTER.search(before):
                    out.append((key, loc))
    return out
