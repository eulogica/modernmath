"""Tests of the form of formal/data/<source>-lean.json (formal/tools/lean_data.py): that the
short lists of dependencies give the whole ones back, and that copies are joined and cut
without losing any.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import contextlib
import io
import json
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "formal" / "tools"))

import formal  # noqa: E402
import lean_data  # noqa: E402

PIN = formal.sources()["mathlib"]["commit"]


def whole(steps):
    """What each name reaches, found by repeating the steps until nothing new comes: a way
    of its own, so that the tests do not rest on formal.reached alone."""
    out = {name: set(us) for name, us in steps.items()}
    while True:
        more = {name: set().union(us, *(out.get(u, ()) for u in us)) for name, us in out.items()}
        if more == out:
            return {name: us - {name} for name, us in out.items()}
        out = more


def constants(seed, size=60, linked=25, rings=3):
    """A made-up library: constant -> the constants it refers to, without cycles but for a
    few rings of two or three (mutually inductive types), and the names that are linked."""
    rng = random.Random(seed)
    names = [f"c{i:02}" for i in range(size)]
    refs = {name: set(rng.sample(names[:i], min(i, rng.randrange(4)))) for i, name in enumerate(names)}
    for _ in range(rings):
        at = rng.randrange(size - 3)
        ring = names[at:at + rng.choice((2, 3))]
        for a, b in zip(ring, ring[1:] + ring[:1]):
            refs[a].add(b)
    return refs, set(rng.sample(names, linked))


def data(lists, **extra):
    return dict(source="mathlib", commit=PIN, note="n", declarations={
        name: dict(lean_kind="theorem", axioms=["propext"], uses_linked=list(us), uses=["Eq", name])
        for name, us in lists.items()}, **extra)


def joined(decls, *copies):
    """lean_data.join of some copies, written to files, and what it printed."""
    with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()) as said:
        paths = []
        for i, copy in enumerate(copies):
            paths.append(Path(tmp) / f"{i}.json")
            paths[-1].write_text(json.dumps(copy), encoding="utf-8")
        return lean_data.join("mathlib", paths, sorted(decls)), said.getvalue()


class Lists(unittest.TestCase):
    def test_the_short_lists_give_the_whole_lists_back(self):
        for seed in range(60):
            with self.subTest(seed=seed):
                refs, linked = constants(seed)
                # The older extraction: every linked declaration reached, through anything.
                everything = whole(refs)
                old = {name: everything[name] & linked for name in linked}
                # The extraction as it is now: the search stops at a linked declaration.
                new = lean_data.cut(refs, linked)
                short = lean_data.reduced(new)
                self.assertEqual({name: formal.reached(new, name) for name in linked}, old)
                self.assertEqual({name: formal.reached(short, name) for name in linked}, old)
                self.assertEqual(whole(short), old)
                self.assertEqual({name: formal.reached(old, name) for name in linked}, old)
                self.assertEqual(lean_data.reduced(old), short)

    def test_no_name_can_be_left_out_of_the_short_lists(self):
        for seed in range(20):
            refs, linked = constants(seed)
            short = lean_data.reduced(lean_data.cut(refs, linked))
            for name, us in short.items():
                for u in us:
                    less = dict(short, **{name: [x for x in us if x != u]})
                    self.assertNotIn(u, formal.reached(less, name), (seed, name, u))

    def test_a_dependency_through_another_is_left_out(self):
        self.assertEqual(lean_data.reduced({"a": ["b", "c"], "b": ["c"], "c": []}),
                         {"a": ["b"], "b": ["c"], "c": []})

    def test_names_that_reach_each_other_stand_in_a_ring(self):
        self.assertEqual(lean_data.reduced({"b": ["c", "a", "z"], "a": ["b", "z"], "c": ["a", "b"], "z": [],
                                            "x": ["a", "b", "c", "z"]}),
                         {"a": ["b", "z"], "b": ["c"], "c": ["a"], "z": [], "x": ["a"]})

    def test_a_long_chain_needs_no_recursion(self):
        chain = {i: [i + 1] for i in range(5000)} | {5000: []}
        self.assertEqual(lean_data.reduced(chain), chain)
        self.assertEqual(len(formal.reached(chain, 0)), 5000)


class Text(unittest.TestCase):
    LISTS = {"B.«structure»": ["C"], "A": ["B.«structure»", "C"], "C": [], "ℝ": []}

    def test_three_lines_for_a_record_in_the_order_of_the_names(self):
        text = lean_data.text_of(data(self.LISTS))
        self.assertEqual(text, (
            f'{{\n"source":"mathlib",\n"commit":"{PIN}",\n"note":"n",\n"declarations":{{\n'
            '"A":{"lean_kind":"theorem","axioms":["propext"],\n "uses_linked":["B.«structure»"],\n "uses":["Eq","A"]},\n'
            '"B.«structure»":{"lean_kind":"theorem","axioms":["propext"],\n "uses_linked":["C"],\n "uses":["Eq","B.«structure»"]},\n'
            '"C":{"lean_kind":"theorem","axioms":["propext"],\n "uses_linked":[],\n "uses":["Eq","C"]},\n'
            '"ℝ":{"lean_kind":"theorem","axioms":["propext"],\n "uses_linked":[],\n "uses":["Eq","ℝ"]}\n}}\n'))

    def test_the_text_is_json_and_does_not_change_when_written_again(self):
        text = lean_data.text_of(data(self.LISTS))
        again = json.loads(text)
        self.assertEqual(lean_data.text_of(again), text)
        self.assertEqual(again["declarations"]["C"],
                         dict(lean_kind="theorem", axioms=["propext"], uses_linked=[], uses=["Eq", "C"]))

    def test_the_older_form_gives_the_same_text(self):
        for seed in range(10):
            refs, linked = constants(seed)
            everything = whole(refs)
            old = data({name: sorted(everything[name] & linked, reverse=True) for name in linked})
            self.assertEqual(lean_data.text_of(old), lean_data.text_of(data(lean_data.cut(refs, linked))))

    def test_a_record_keeps_only_the_fields_of_the_extraction(self):
        copy = data({"A": []})
        copy["declarations"]["A"]["signature"] = "theorem A : True"
        self.assertNotIn("signature", lean_data.text_of(copy))


class Join(unittest.TestCase):
    def test_a_copy_is_cut_to_the_links_of_a_branch_as_lean_would_read_them(self):
        for seed in range(20):
            refs, linked = constants(seed)
            everything = whole(refs)
            fewer = set(sorted(linked)[::2])
            read = lean_data.text_of(data(lean_data.cut(refs, fewer)))
            for lists in (lean_data.reduced(lean_data.cut(refs, linked)),
                          {name: everything[name] & linked for name in linked}):
                got, said = joined(fewer, data({n: sorted(us) for n, us in lists.items()}))
                self.assertEqual(lean_data.text_of(got), read)
                self.assertEqual(said, "")

    def test_two_copies_know_together_what_neither_knew(self):
        # new depends on mid (linked on the other side only) through low, which both link.
        ours = data({"new": ["low"], "low": []})
        theirs = data({"low": ["mid"], "mid": []})
        got, said = joined({"new", "low", "mid"}, ours, theirs)
        self.assertEqual(formal.reached({n: i["uses_linked"] for n, i in got["declarations"].items()}, "new"),
                         {"low", "mid"})
        self.assertIn("not yet exact", said)

    def test_a_name_without_a_record_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "No record for gone"):
            joined({"a"}, data({"a": ["gone"]}))

    def test_a_copy_at_another_commit_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "pins mathlib at"):
            joined({"a"}, dict(data({"a": []}), commit="0" * 40))

    def test_what_is_neither_a_file_nor_a_revision_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "is not a file"):
            lean_data.read_copy("mathlib", "no-such-revision")


class Compare(unittest.TestCase):
    def test_the_two_forms_say_the_same(self):
        old, new = data({"a": ["b", "c"], "b": ["c"], "c": []}), data({"a": ["b"], "b": ["c"], "c": []})
        self.assertEqual(lean_data.differences(old, new), ([], 3, 3))

    def test_a_missing_dependency_is_found(self):
        # The older form after git joined it line by line: a uses b and b uses c, but not a c.
        old = data({"a": ["b", "d"], "b": ["c", "d"], "c": [], "d": []})
        found, before, after = lean_data.differences(old, json.loads(lean_data.text_of(old)))
        self.assertEqual(found, ["a: only the new copy has it depend on c"])
        self.assertEqual((before, after), (4, 5))

    def test_other_differences_are_found(self):
        old, new = data({"a": [], "b": []}), data({"b": [], "c": []})
        new["declarations"]["b"]["axioms"] = []
        self.assertEqual(lean_data.differences(old, new)[0],
                         ["a: only in the old copy", "c: only in the new copy", "b: another axioms"])


class Check(unittest.TestCase):
    def found(self, text):
        with tempfile.TemporaryDirectory() as tmp, patch.object(lean_data.formal, "FORMAL", Path(tmp)):
            (Path(tmp) / "data").mkdir()
            (Path(tmp) / "data" / "mathlib-lean.json").write_text(text, encoding="utf-8")
            return lean_data.problems()

    def test_the_form_of_the_writer_is_accepted(self):
        self.assertEqual(self.found(lean_data.text_of(data({"a": ["b", "c"], "b": ["c"], "c": []}))), [])

    def test_whole_lists_and_other_layouts_are_refused(self):
        short = lean_data.text_of(data({"a": ["b", "c"], "b": ["c"], "c": []}))
        for text in (short.replace('"uses_linked":["b"]', '"uses_linked":["b","c"]'),
                     json.dumps(json.loads(short), indent=1, sort_keys=True) + "\n"):
            self.assertNotEqual(text, short)
            self.assertEqual(len(self.found(text)), 1)
            self.assertIn("lean_data.py join mathlib", self.found(text)[0])

    def test_a_name_without_a_record_is_refused(self):
        self.assertIn("no record for gone", self.found(lean_data.text_of(data({"a": ["gone"]})))[0])

    def test_the_data_of_the_repository_are_in_the_form(self):
        self.assertEqual(lean_data.problems(), [])


class Sites(unittest.TestCase):
    def test_the_sites_read_the_same_statements_from_both_forms(self):
        old = {"a": ["c", "b", "d"], "b": ["d", "c"], "c": ["d"], "d": [], "other": []}
        labels = {"thm:a": ["a", "other"], "def:b": ["b"], "def:c": ["c"], "thm:c": ["c"], "def:d": ["d"]}
        seen = []
        for lists in (old, lean_data.reduced(old)):
            F = formal.Formal.__new__(formal.Formal)
            F._steps, F.data = {}, {"mathlib": data(lists)}
            F.links = {label: [dict(source="mathlib", decls=ds)] for label, ds in labels.items()}
            seen.append({label: F.lean_uses(ls[0]) for label, ls in F.links.items()})
        self.assertEqual(seen[0], seen[1])
        self.assertEqual(seen[1], {"thm:a": ["def:b", "def:c", "thm:c", "def:d"], "def:b": ["def:c", "thm:c", "def:d"],
                                   "def:c": ["def:d"], "thm:c": ["def:d"], "def:d": []})

    def test_a_link_to_the_code_of_modernmath_uses_nothing(self):
        F = formal.Formal.__new__(formal.Formal)
        F._steps, F.data, F.links = {}, {}, {}
        self.assertEqual(F.lean_uses(dict(source="modernmath", decls=["ModernMath.a"])), [])


if __name__ == "__main__":
    unittest.main()
