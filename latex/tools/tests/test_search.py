"""Tests of latex/tools/search.py: the index and the text of the search come from one build.

The text (text-<id>.json) is paired with the index (index-v2.json) by search.js; these tests
check, on the whole of ModernMath, that the id of the text changes with everything that can
change which statement a text belongs to, that check() refuses an index and a text of
different builds and malformed rows, and that write() writes the two files together and
nothing that an earlier search.js would pair with them.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import layout  # noqa: E402
import search  # noqa: E402
import site_map  # noqa: E402

SRC = site_map.read(layout.LATEX)
DATA = search.build(SRC)
TEXT = search.build_text(SRC)


def labels_of(data):
    return [s[0] for s in data["statements"]]


def with_id(text):
    """A text whose id is that of its contents, as build_text() writes it."""
    t = copy.deepcopy(text)
    t["id"] = search.text_id(t["labels"], t["statements"], t["proofs"])
    return t


class TheWholeCorpus(unittest.TestCase):
    def test_index_and_text_agree(self):
        self.assertEqual(search.check(DATA, TEXT), [])
        self.assertEqual(TEXT["labels"], labels_of(DATA))
        self.assertEqual(len(TEXT["statements"]), len(DATA["statements"]))
        self.assertEqual(len(set(TEXT["labels"])), len(TEXT["labels"]))

    def test_every_proof_names_its_statement(self):
        """Each proof row points to the statement whose label is the proof's target."""
        number = {label: i for i, label in enumerate(TEXT["labels"])}
        names = search.names_of(SRC)
        expected = []
        for p in SRC["proofs"]:
            if p["target"] in number:
                text = search.plain_text(p["text"], names)
                if text:
                    expected.append([number[p["target"]], text])
        self.assertEqual(TEXT["proofs"], expected)
        for i, _ in TEXT["proofs"]:
            self.assertIn(TEXT["labels"][i], number)

    def test_id_is_deterministic(self):
        again = search.build_text(site_map.read(layout.LATEX))
        self.assertEqual(again["id"], TEXT["id"])
        self.assertEqual(TEXT["id"], search.text_id(TEXT["labels"], TEXT["statements"], TEXT["proofs"]))
        self.assertRegex(TEXT["id"], r"^[0-9a-f]{64}$")
        self.assertEqual(search.text_file(TEXT["id"]), f"text-{TEXT['id'][:16]}.json")


class TheIdChanges(unittest.TestCase):
    """Every change that can move a text to another statement changes the id (and the file)."""

    def changed(self, edit):
        t = copy.deepcopy(TEXT)
        edit(t)
        return search.text_id(t["labels"], t["statements"], t["proofs"]) != TEXT["id"]

    def test_insertion(self):
        def edit(t):
            t["labels"].insert(5, "thm:new")
            t["statements"].insert(5, "A new statement.")
            t["proofs"] = [[i + (i >= 5), x] for i, x in t["proofs"]]
        self.assertTrue(self.changed(edit))

    def test_deletion(self):
        def edit(t):
            del t["labels"][5], t["statements"][5]
            t["proofs"] = [[i - (i > 5), x] for i, x in t["proofs"] if i != 5]
        self.assertTrue(self.changed(edit))

    def test_reordering_with_the_same_length(self):
        def edit(t):
            for key in ("labels", "statements"):
                t[key][3], t[key][4] = t[key][4], t[key][3]
        self.assertTrue(self.changed(edit))

    def test_labels_alone_reordered(self):
        def edit(t):
            t["labels"][3], t["labels"][4] = t["labels"][4], t["labels"][3]
        self.assertTrue(self.changed(edit))

    def test_statement_body(self):
        self.assertTrue(self.changed(lambda t: t["statements"].__setitem__(7, t["statements"][7] + " ")))

    def test_proof_body(self):
        self.assertTrue(self.changed(lambda t: t["proofs"][0].__setitem__(1, t["proofs"][0][1] + ".")))

    def test_proof_retargeted(self):
        def edit(t):
            i, x = t["proofs"][0]
            t["proofs"][0] = [i + 1, x]
        self.assertTrue(self.changed(edit))

    def test_proof_moved_with_its_neighbour(self):
        """Two proofs exchange their statements: same multiset of rows, another id."""
        def edit(t):
            a, b = t["proofs"][0], t["proofs"][1]
            t["proofs"][0], t["proofs"][1] = [b[0], a[1]], [a[0], b[1]]
        self.assertTrue(self.changed(edit))

    def test_label_renamed(self):
        self.assertTrue(self.changed(lambda t: t["labels"].__setitem__(9, t["labels"][9] + "-x")))

    def test_nothing_changed(self):
        self.assertFalse(self.changed(lambda t: None))

    def test_unicode_is_hashed_as_utf8(self):
        """The id of a text with non-ASCII characters: the SHA-256 of its UTF-8 JSON."""
        import hashlib
        blob = '["modernmath-search-text",2,["a:b"],["ℓ∞ σ — é"],[[0,"∀x"]]]'
        self.assertEqual(search.text_id(["a:b"], ["ℓ∞ σ — é"], [[0, "∀x"]]),
                         hashlib.sha256(blob.encode("utf-8")).hexdigest())


class CheckRefuses(unittest.TestCase):
    def problems(self, data=None, text=None):
        return search.check(data if data is not None else DATA, text if text is not None else TEXT)

    def stale(self, edit_labels):
        """An index of another build: the labels changed by edit_labels."""
        d = copy.deepcopy(DATA)
        rows = d["statements"]
        edit_labels(rows)
        return d

    def test_stale_index_with_new_text(self):
        d = self.stale(lambda rows: rows.insert(0, ["thm:old", "theorem", "0.1", "", "", 0, "", 0]))
        self.assertTrue(any("labels" in p for p in self.problems(d)))

    def test_new_index_with_stale_text(self):
        t = copy.deepcopy(TEXT)
        del t["labels"][0], t["statements"][0]
        t["proofs"] = [[i - 1, x] for i, x in t["proofs"] if i]
        self.assertTrue(self.problems(text=with_id(t)))

    def test_equal_length_reordering(self):
        d = self.stale(lambda rows: rows.__setitem__(slice(3, 5), [rows[4], rows[3]]))
        self.assertTrue(any("labels" in p for p in self.problems(d)))

    def test_duplicate_labels(self):
        d = copy.deepcopy(DATA)
        d["statements"][1][0] = d["statements"][0][0]
        t = copy.deepcopy(TEXT)
        t["labels"][1] = t["labels"][0]
        found = self.problems(d, with_id(t))
        self.assertTrue(any("more than one" in p for p in found), found)

    def test_missing_fields(self):
        for key in ("labels", "statements", "proofs", "format"):
            t = copy.deepcopy(TEXT)
            del t[key]
            self.assertTrue(self.problems(text=t), key)
        d = copy.deepcopy(DATA)
        d["statements"][2] = []
        self.assertTrue(self.problems(d))

    def test_malformed_proofs(self):
        n = len(TEXT["labels"])
        for bad in ([n, "x"], [-1, "x"], ["3", "x"], [True, "x"], [1.0, "x"], [3], [3, ""], [3, None], "3 x"):
            t = copy.deepcopy(TEXT)
            t["proofs"][0] = bad
            self.assertTrue(self.problems(text=t), bad)

    def test_malformed_statement_text(self):
        t = copy.deepcopy(TEXT)
        t["statements"][0] = None
        self.assertTrue(self.problems(text=t))

    def test_wrong_id(self):
        t = copy.deepcopy(TEXT)
        t["statements"][0] += " changed"
        self.assertTrue(any("id" in p for p in self.problems(text=t)))

    def test_wrong_format(self):
        t = copy.deepcopy(TEXT)
        t["format"] = 1
        self.assertTrue(self.problems(text=t))


class Write(unittest.TestCase):
    def test_writes_the_index_and_its_text_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "search"
            out.mkdir()
            for name in ("index.json", "text.json", "text-0123456789abcdef.json"):
                (out / name).write_text("{}", encoding="utf-8", newline="\n")
            search.write(tmp, DATA, TEXT)
            name = search.text_file(TEXT["id"])
            self.assertEqual(sorted(p.name for p in out.iterdir()),
                             sorted([search.INDEX, name, "search.js", "index.html"]))
            data = json.loads((out / search.INDEX).read_text(encoding="utf-8"))
            text = json.loads((out / name).read_text(encoding="utf-8"))
            self.assertEqual(data["text"], dict(file=name, id=TEXT["id"], statements=len(TEXT["statements"]),
                                                proofs=len(TEXT["proofs"])))
            self.assertEqual(text, TEXT)
            self.assertEqual(search.check(data, text), [])
            self.assertEqual({k: v for k, v in data.items() if k != "text"}, DATA)

    def test_refuses_index_and_text_of_different_builds(self):
        d = copy.deepcopy(DATA)
        d["statements"].insert(0, ["thm:other", "theorem", "0.1", "", "", 0, "", 0])
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SystemExit):
                search.write(tmp, d, TEXT)
            self.assertFalse((Path(tmp) / "search" / search.INDEX).exists())


if __name__ == "__main__":
    unittest.main()
