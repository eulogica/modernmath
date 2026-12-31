"""Tests of latex/tools/tag_preflight.py: branches that are right one by one are compared
before they are merged, and what cannot be compared is refused.

Each test writes the commits of a small encyclopaedia with one area, or two, and never
touches this repository.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import tag_preflight  # noqa: E402
import tags  # noqa: E402

GROUPS, ALGEBRAS = ("20-group-theory", "E"), ("16-associative-rings", "C")
LEDGER = "# Permanent tags\n0001 sec:front\nE000 sec:groups\nE001 thm:old\nE002 thm:gone\n"
OLD = "\\section{Groups}\\label{sec:groups}\n" + "\\begin{theorem}\\label{thm:old}Old.\\end{theorem}\n"


def theorem(label, text="Text."):
    return f"\\begin{{theorem}}\\label{{{label}}}\n{text}\n\\end{{theorem}}\n"


def tree(ledger=LEDGER, pages=None, parts=(GROUPS,), **more):
    """The files of a commit. pages: {stem: text}, beside the page of groups and the front matter."""
    pages = {"20-group-theory/01-groups": OLD, **(pages or {})}
    files = {"latex/tags": ledger, "latex/entries/00-modernmath.tex": "\\section{Front}\\label{sec:front}\n",
             "latex/tools/layout.py": f"PARTS = {[(slug, slug, block) for slug, block in parts]!r}\n",
             "latex/modernmath.tex": "\\input{entries/00-modernmath}\n" + "".join(
                 f"\\input{{entries/{slug}/part}}\n" for slug, _ in parts)}
    for slug, _ in parts:
        files[f"latex/entries/{slug}/part.tex"] = "".join(
            f"\\input{{entries/{stem}}}\n" for stem in pages if stem.startswith(slug))
    files.update({f"latex/entries/{stem}.tex": text for stem, text in pages.items()})
    files.update(more.get("files", {}))
    return files


def branch(*pairs, page="02-new", ledger=LEDGER, text="Text.", **more):
    """A commit whose page defines the labels of the pairs, with their lines in latex/tags."""
    return tree(ledger + "".join(f"{tag} {label}\n" for tag, label in pairs),
                {f"20-group-theory/{page}": "".join(theorem(label, text) for _, label in pairs)}, **more)


class Repository(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.time = 1700000000

    def commits(self, **commits):
        """Write commits, each as (parents, files), with a branch of its name; in one go."""
        out, marks = [], {}
        for name, (parents, files) in commits.items():
            # A time of its own: two commits with the same files and parents would else be one.
            self.time += 1
            out.append(f"commit refs/heads/{name}\nmark :{self.time}\n"
                       f"committer Test <test@example.org> {self.time} +0000\ndata 0\n".encode())
            for i, parent in enumerate(parents):
                at = f":{marks[parent]}" if parent in marks else f"refs/heads/{parent}^0"
                out.append(f"{'merge' if i else 'from'} {at}\n".encode())
            marks[name] = self.time
            out.append(b"deleteall\n")
            for path, text in files.items():
                raw = text if isinstance(text, bytes) else text.encode()
                out.append(f"M 100644 inline {path}\ndata {len(raw)}\n".encode() + raw + b"\n")
        subprocess.run(["git", "-C", str(self.root), "fast-import", "--quiet", "--force"], input=b"".join(out), check=True)

    def call(self, *args):
        """(exit status, answer)."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            status = tag_preflight.main([*args, "--json"], root=self.root)
        return status, json.loads(out.getvalue())

    def kinds(self, *args, status=1):
        got, answer = self.call(*args)
        self.assertEqual(got, status, answer)
        return [(f["kind"], f.get("tag"), f.get("label")) for f in answer["findings"]]


class Collisions(Repository):
    def test_two_branches_that_pass_alone_and_collide_together(self):
        self.commits(main=([], tree()), a=(["main"], branch(("E003", "thm:a"), page="02-a")),
                     b=(["main"], branch(("E003", "thm:b"), ("E004", "thm:c"), page="03-b")))
        for name in "ab":
            self.assertEqual(self.kinds("--base", "main", "--candidate", name, status=0), [])
        status, answer = self.call("--base", "main", "--sibling", "#1", "a", "--candidate", "b", "--name", "#2")
        self.assertEqual(status, 1)
        [found] = answer["findings"]
        self.assertEqual((found["kind"], found["owner"], found["tag"], found["label"], found["accepted_label"],
                          found["accepted_owner"]), ("tag-collision", "#2", "E003", "thm:b", "thm:a", "#1"))
        self.assertEqual(found["path"], "latex/tags:6")
        self.assertEqual(found["defined"], "latex/entries/20-group-theory/03-b.tex:1")
        self.assertEqual(found["head"], answer["branches"][1]["head"])
        self.assertEqual(found["base"], answer["base"]["head"])
        # E004 stays, and the forecast goes on from the highest tag.
        self.assertEqual(answer["forecast"], [dict(owner="#2", label="thm:b", old="E003", new="E005")])

    def test_the_order_decides_who_keeps_the_tag(self):
        self.commits(main=([], tree()), a=(["main"], branch(("E003", "thm:a"), page="02-a")),
                     b=(["main"], branch(("E003", "thm:b"), page="03-b")))
        self.assertEqual(self.kinds("--base", "main", "--sibling", "b", "b", "--candidate", "a"),
                         [("tag-collision", "E003", "thm:a")])

    def test_a_late_parent_makes_the_answer_stale(self):
        self.commits(main=([], tree()), b=(["main"], branch(("E003", "thm:b"), page="03-b")))
        _, before = self.call("--base", "main", "--candidate", "b")
        same = ["--base", "main", "--candidate", "b", "--expect", before["state"]]
        self.assertEqual(self.kinds(*same, status=0), [])
        self.commits(main=(["main"], branch(("E003", "thm:a"), page="02-a")))
        self.assertEqual([k for k, *_ in self.kinds(*same)], ["tag-collision", "stale"])

    def test_a_tag_that_was_given_to_a_later_branch_by_the_forecast(self):
        self.commits(main=([], tree()), a=(["main"], branch(("E003", "thm:a"), page="02-a")),
                     b=(["main"], branch(("E003", "thm:b"), page="03-b")),
                     c=(["main"], branch(("E003", "thm:c"), ("E004", "thm:d"), page="04-c")))
        _, answer = self.call("--base", "main", "--sibling", "a", "a", "--sibling", "b", "b", "--candidate", "c")
        self.assertEqual([(f["label"], f["new"]) for f in answer["forecast"]],
                         [("thm:b", "E004"), ("thm:c", "E005"), ("thm:d", "E006")])


class SameLabel(Repository):
    def pair(self, a, b):
        self.commits(main=([], tree()), a=(["main"], a), b=(["main"], b))
        return self.call("--base", "main", "--sibling", "a", "a", "--candidate", "b", "--name", "b")

    def test_one_label_for_two_items(self):
        status, answer = self.pair(branch(("E003", "def:x"), page="02-a", text="One."),
                                   branch(("E003", "thm:b"), ("E004", "def:x"), page="03-b", text="Another."))
        self.assertEqual(status, 1)
        conflict = next(f for f in answer["findings"] if f["kind"] == "label-conflict")
        self.assertEqual((conflict["tag"], conflict["accepted_tag"], conflict["accepted_owner"]), ("E004", "E003", "a"))
        self.assertTrue(conflict["accepted_defined"].endswith("02-a.tex:1"))
        # It is told once, not again as a label that two pages define.
        self.assertNotIn("duplicate-definition", [f["kind"] for f in answer["findings"]])

    def test_one_label_under_tags_that_are_all_different(self):
        """Each code belongs to one label, in either order; only the label is taken twice."""
        one = branch(("E003", "def:x"), ("E004", "thm:a"), page="02-a", text="One.")
        another = branch(("E005", "def:x"), ("E006", "thm:b"), page="03-b", text="Another.")
        self.assertEqual([f["kind"] for f in self.pair(one, another)[1]["findings"]], ["label-conflict"])
        self.assertEqual(self.kinds("--base", "main", "--sibling", "b", "b", "--candidate", "a"),
                         [("label-conflict", "E003", "def:x")])
        renamed = branch(("E005", "def:other-x"), ("E006", "thm:b"), page="03-b", text="Another.")
        self.setUp()
        self.assertEqual(self.pair(one, renamed)[0], 0)

    def test_one_item_with_two_tags(self):
        status, answer = self.pair(branch(("E003", "thm:a")), branch(("E003", "thm:0"), ("E004", "thm:a")))
        self.assertEqual(status, 1)
        self.assertIn(("same-item-retagged", "thm:a"), [(f["kind"], f.get("label")) for f in answer["findings"]])

    def test_the_same_line_for_two_texts(self):
        status, answer = self.pair(branch(("E003", "thm:a"), page="02-a", text="One."),
                                   branch(("E003", "thm:a"), page="03-b", text="Another."))
        self.assertEqual(status, 1)
        self.assertEqual({f["kind"] for f in answer["findings"]},
                         {"independent-definitions", "duplicate-definition"})

    def test_the_same_line_for_the_same_text(self):
        """As after a squash merge: no common ancestor has it, but it is one item."""
        status, answer = self.pair(branch(("E003", "thm:a")), branch(("E003", "thm:a")))
        self.assertEqual((status, answer["branches"][1]["copied"]), (0, 1))


class Stacked(Repository):
    def setUp(self):
        super().setUp()
        first, second = theorem("thm:a"), theorem("thm:b")
        self.commits(main=([], tree()), a=(["main"], branch(("E003", "thm:a"), page="02-a")),
                     b=(["a"], tree(LEDGER + "E003 thm:a\nE004 thm:b\n",
                                    {"20-group-theory/02-a": first, "20-group-theory/03-b": second})))

    def test_a_branch_is_compared_with_its_own_parent(self):
        status, answer = self.call("--base", "main", "--sibling", "#1", "a", "--candidate", "b",
                                   "--candidate-base", "a")
        self.assertEqual((status, answer["branches"][1]["added"]), (0, 1))

    def test_what_it_inherits_is_no_second_definition(self):
        status, answer = self.call("--base", "main", "--sibling", "#1", "a", "--candidate", "b")
        self.assertEqual((status, answer["branches"][1]["added"], answer["branches"][1]["inherited"]), (0, 2, 1))

    def test_an_inherited_line_whose_tag_was_taken_is_told_once(self):
        self.commits(main=(["main"], branch(("E003", "thm:0"), page="09-z")))
        _, answer = self.call("--base", "main", "--sibling", "#1", "a", "main", "--candidate", "b",
                              "--candidate-base", "a")
        self.assertEqual([(f["owner"], f["kind"], f["label"]) for f in answer["findings"]],
                         [("#1", "tag-collision", "thm:a"), ("candidate", "tag-collision", "thm:b")])

    def test_a_parent_that_is_left_out(self):
        status, answer = self.call("--base", "main", "--candidate", "b", "--candidate-base", "a")
        self.assertEqual((status, answer["status"]), (2, "incomplete"))
        self.assertIn("give its parent first", answer["error"])


class OneBranch(Repository):
    def one(self, files, status=1, base=None):
        self.commits(main=([], base or tree()), b=(["main"], files))
        return self.kinds("--base", "main", "--candidate", "b", status=status)

    def test_a_published_line_changed_moved_or_dropped(self):
        for lines in (LEDGER.replace("E001 thm:old", "E009 thm:old"), LEDGER.replace("E002 thm:gone\n", ""),
                      LEDGER.replace("E000 sec:groups\nE001 thm:old\n", "E001 thm:old\nE000 sec:groups\n"),
                      LEDGER.replace("# Permanent tags\n", ""), LEDGER.replace("\n", "\r\n")):
            with self.subTest(lines=lines):
                self.setUp()
                self.assertIn("altered-prefix", [k for k, *_ in self.one(tree(lines))])

    def test_a_line_that_the_base_itself_changed(self):
        self.commits(main=([], tree()), b=(["main"], branch(("E003", "thm:b"))))
        self.commits(main=(["main"], tree(LEDGER.replace("E002 thm:gone\n", ""))))
        self.assertIn("altered-prefix", [k for k, *_ in self.kinds("--base", "main", "--candidate", "b")])

    def test_a_retired_tag_is_kept(self):
        """No page defines thm:gone any more. Its line stays, and its tag is not given again."""
        self.assertEqual(self.one(branch(("E003", "thm:b")), status=0), [])
        self.setUp()
        self.assertIn(("tag-collision", "E002", "thm:b"), self.one(branch(("E002", "thm:b"))))

    def test_lines_repeated_or_malformed(self):
        self.assertEqual(self.one(branch(("E003", "thm:b"), ledger=LEDGER + "E003 thm:b\n")),
                         [("duplicate-line", "E003", "thm:b")])
        for line in ("E03 thm:b", "e003 thm:b", "E003", "E003 thm:b twice"):
            with self.subTest(line=line):
                self.setUp()
                self.assertIn("malformed", [k for k, *_ in self.one(tree(LEDGER + line + "\n"))])

    def test_two_tags_for_a_label_and_two_labels_for_a_tag(self):
        found = self.one(tree(LEDGER + "E003 thm:b\nE004 thm:b\nE005 thm:c\nE005 thm:d\n",
                              {"20-group-theory/02-b": theorem("thm:b") + theorem("thm:c") + theorem("thm:d")}))
        self.assertIn(("label-retagged", None, "thm:b"), found)
        self.assertIn(("tag-reuse", "E005", None), found)

    def test_a_label_that_two_pages_define(self):
        pages = {"20-group-theory/02-b": theorem("thm:b"), "20-group-theory/03-c": theorem("thm:b")}
        self.assertEqual(self.one(tree(LEDGER + "E003 thm:b\n", pages)), [("duplicate-definition", None, "thm:b")])

    def test_a_wrong_block_a_missing_label_and_a_label_without_a_tag(self):
        self.assertEqual(self.one(branch(("C000", "thm:b"), parts=(ALGEBRAS, GROUPS)),
                                  base=tree(parts=(ALGEBRAS, GROUPS))), [("wrong-block", "C000", "thm:b")])
        self.setUp()
        self.assertEqual(self.one(tree(LEDGER + "E003 thm:nowhere\n")), [("missing-label", "E003", "thm:nowhere")])
        self.setUp()
        self.assertEqual(self.one(tree(pages={"20-group-theory/02-b": theorem("thm:b")})),
                         [("untagged-label", None, "thm:b")])

    def test_what_a_page_moves_is_not_defined_twice(self):
        moved = tree(pages={"20-group-theory/01-groups": OLD.split("\n")[0] + "\n",
                            "20-group-theory/02-b": OLD.split("\n")[1] + "\n"})
        self.assertEqual(self.one(moved, status=0), [])


class Blocks(Repository):
    def test_a_full_block(self):
        parts = (("19-k-theory", "ZK"),)
        page = {"20-group-theory/01-groups": "", "19-k-theory/01-a": theorem("thm:last")}
        ledger = "0001 sec:front\nZKZY thm:last\n"
        self.commits(main=([], tree(ledger, page, parts)),
                     a=(["main"], tree(ledger + "ZKZZ thm:a\n", {**page, "19-k-theory/02-a": theorem("thm:a")}, parts)),
                     b=(["main"], tree(ledger + "ZKZZ thm:b\n", {**page, "19-k-theory/03-b": theorem("thm:b")}, parts)))
        self.assertEqual(self.kinds("--base", "main", "--sibling", "a", "a", "--candidate", "b"),
                         [("tag-collision", "ZKZZ", "thm:b"), ("exhausted-block", None, "thm:b")])

    def test_two_new_areas_with_one_block(self):
        """Each takes the first free block, as AGENTS.md says."""
        def area(slug, label):
            return tree(LEDGER + f"ZL00 {label}\n", {f"{slug}/01-a": theorem(label)}, (GROUPS, (slug, "ZL")))
        self.commits(main=([], tree()), a=(["main"], area("45-integral-equations", "thm:a")),
                     b=(["main"], area("70-mechanics", "thm:b")))
        self.assertEqual([k for k, *_ in self.kinds("--base", "main", "--sibling", "a", "a", "--candidate", "b")],
                         ["tag-collision", "block"])

    def test_the_files_of_a_branch_are_not_run(self):
        files = tree()
        files["latex/tools/layout.py"] = "raise SystemExit('run')\n" + files["latex/tools/layout.py"]
        self.commits(main=([], files), b=(["main"], files))
        self.assertEqual(self.kinds("--base", "main", "--candidate", "b", status=0), [])


class Input(Repository):
    def test_a_missing_commit(self):
        self.commits(main=([], tree()))
        for args in (("--base", "no-such", "--candidate", "main"), ("--base", "main", "--candidate", "no-such"),
                     ("--base", "main", "--candidate", "main", "--candidate-base", "no-such"),
                     ("--base", "main", "--candidate", "main", "--certificates", "no-such")):
            status, answer = self.call(*args)
            self.assertEqual((status, answer["status"]), (2, "incomplete"), args)

    def test_no_common_history_no_file_and_a_shallow_clone(self):
        nothing = tree()
        del nothing["latex/tags"]
        self.commits(main=([], tree()), apart=([], tree()), nothing=(["main"], nothing))
        for name in ("apart", "nothing"):
            self.assertEqual(self.call("--base", "main", "--candidate", name)[0], 2, name)
        (self.root / ".git" / "shallow").write_text(self.sha("main") + "\n")
        self.assertIn("shallow", self.call("--base", "main", "--candidate", "main")[1]["error"])

    def sha(self, name):
        return tag_preflight.git(self.root, "rev-parse", name).decode().strip()

    def test_the_same_input_gives_the_same_answer(self):
        self.commits(main=([], tree()), a=(["main"], branch(("E003", "thm:a"), page="02-a")),
                     b=(["main"], branch(("E003", "thm:b"), page="03-b")))
        args = ("--base", "main", "--sibling", "a", "a", "--candidate", "b")
        self.assertEqual(self.call(*args), self.call(*args))
        turned = self.call("--base", "main", "--sibling", "b", "b", "--candidate", "a")
        self.assertNotEqual(self.call(*args)[1]["state"], turned[1]["state"])


class Certificates(Repository):
    def certificate(self, tag, label, name=None):
        return {f"certificates/{name or tag}.json": json.dumps(dict(tag=tag, label=label))}

    def with_certificate(self, files, candidate=None):
        self.commits(main=([], tree()), a=(["main"], branch(("E003", "thm:a"), page="02-a")),
                     b=(["main"], candidate or branch(("E003", "thm:b"), page="03-b")), certificates=([], files))
        return self.kinds("--base", "main", "--sibling", "a", "a", "--candidate", "b", "--certificates",
                          "certificates")

    def test_one_that_agrees(self):
        self.assertEqual(self.with_certificate(self.certificate("E001", "thm:old")),
                         [("tag-collision", "E003", "thm:b")])

    def test_ones_that_disagree(self):
        """The name of the file, the tag, the label, and what is no certificate at all."""
        for files in (self.certificate("E001", "thm:old", "E000"), self.certificate("E001", "sec:groups"),
                      self.certificate("E777", "thm:old"), {"certificates/E001.json": "{}"},
                      {"certificates/E001.json": '{"tag": "E000", "tag": "E001", "label": "thm:old"}'}):
            with self.subTest(files=files):
                self.setUp()
                self.assertIn("certificate-identity", [k for k, *_ in self.with_certificate(files)])

    def test_a_pair_in_use_is_not_dropped(self):
        self.assertEqual(self.with_certificate(self.certificate("E003", "thm:b")),
                         [("binding-in-use", "E003", "thm:b")])
        self.setUp()
        cited = branch(("E003", "thm:b"), page="03-b",
                       files={"README.md": "See https://modernmath.com/latex/tag/E003.html, not 1E0034.\n"})
        self.assertEqual(self.with_certificate(self.certificate("E001", "thm:old"), cited),
                         [("binding-in-use", "E003", "thm:b")])


class WriteLedger(Repository):
    def setUp(self):
        super().setUp()
        self.parent = LEDGER + "# a comment\nE003 thm:a\n"
        self.commits(old=([], tree()), certificates=([], {"certificates/E001.json": '{"tag":"E001","label":"thm:old"}'}))
        self.commits(main=(["old"], branch(ledger=self.parent, page="02-a") | {
            "latex/entries/20-group-theory/02-a.tex": theorem("thm:a")}))
        self.out = self.root / "ledger"

    def write(self, *pairs, args=()):
        self.commits(b=(["old"], branch(*pairs, page="03-b")))
        return self.call("--base", "main", "--candidate", "b", "--certificates", "certificates",
                         "--write-ledger", str(self.out), *args)

    def test_the_base_stays_and_only_what_collides_goes(self):
        status, answer = self.write(("E003", "thm:b"), ("E005", "thm:c"), ("E004", "thm:d"))
        self.assertEqual((status, answer["written"]), (0, True))
        self.assertEqual(self.out.read_bytes(), (self.parent + "E005 thm:c\nE004 thm:d\n").encode())
        # Then tags.py assign gives the label without a line the tag of the forecast.
        used = {tag for tag, _ in tags.parse_tags(self.out.read_text())}
        self.assertEqual([tags.next_tag(("E",), used)], [f["new"] for f in answer["forecast"]])

    def test_nothing_is_written_while_a_decision_is_open(self):
        """thm:a is on another page of main, with the same tag or with another."""
        for pairs in ([("E003", "thm:a")], [("E003", "thm:b"), ("E004", "thm:a")]):
            status, answer = self.write(*pairs)
            self.assertEqual((status, answer["written"], self.out.exists()), (1, False, False), pairs)

    def test_a_stale_answer_writes_nothing(self):
        status, _ = self.write(("E003", "thm:b"), args=("--expect", "0" * 64))
        self.assertEqual((status, self.out.exists()), (1, False))

    def test_it_takes_one_candidate_and_the_certificates(self):
        for args in (["--sibling", "a", "main", "--certificates", "certificates"], []):
            with self.assertRaises(SystemExit) as stop, contextlib.redirect_stderr(io.StringIO()):
                tag_preflight.main(["--base", "main", "--candidate", "old", "--write-ledger", "x", *args], self.root)
            self.assertEqual(stop.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
