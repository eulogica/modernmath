"""Tests of the money of the public LogiBot (tools/logibot/ledger.py and public.py): that no question
is let in that the limits of the day and the month have no room for, whoever else is asking; that
nothing spent or held is ever forgotten, by a crash, a new start, a full disk or a new month; and
that LogiBot is paused when a cost is not known, until a person has looked.

No test calls Claude, and none needs the Python package anthropic.

  python3 -m unittest discover -s latex/tools/tests -p 'test_logibot_money.py'
"""
import contextlib
import io
import json
import os
import random
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

from test_logibot import Clock

ROOT = Path(__file__).resolve().parents[3]
TOOLS = ROOT / "tools" / "logibot"
sys.path.insert(0, str(TOOLS))

import agent  # noqa: E402
import ledger  # noqa: E402
import public  # noqa: E402

UNSURE = agent.Bill(agent.HOLD, False, "the program broke off")


def cost(dollars):
    return agent.Bill(ledger.units(dollars), True)


class MoneyTest(unittest.TestCase):
    """A data folder, a clock, and gates that share them."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder, self.clock = Path(folder.name) / "data", Clock(2026, 12, 26, 12)
        self.window = io.StringIO()   # what whoever runs the server is told
        said = contextlib.redirect_stderr(self.window)
        said.__enter__()
        self.addCleanup(said.__exit__, None, None, None)

    def gate(self, **how):
        return public.Gate(self.folder, clock=self.clock, **{"paid": True, "per_address": 1000, **how})

    def book(self):
        return ledger.Ledger(self.folder).read()

    def spent(self, **days):
        """A folder in which so much was spent: spent(d2026_12_26="4.95")."""
        ledger.Ledger(self.folder).begin("2026-12-26")
        with ledger.Ledger(self.folder).change() as book:
            for day, dollars in days.items():
                book.add(day[1:].replace("_", "-"), ledger.units(dollars))

    def let_in(self, gate, n=1):
        """The tickets of n questions from different places, or None for those that are not let in."""
        self.places = getattr(self, "places", 0) + n
        return [gate.enter(f"198.51.{(self.places - k) // 250}.{(self.places - k) % 250}")[0] for k in range(n)]

    def command(self, *args):
        """(exit code, what was printed) of a command of ledger.py."""
        out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with contextlib.redirect_stdout(out):
            code = ledger.main(["--data", str(self.folder), *args], self.clock)
            out.flush()
        return code, out.buffer.getvalue().decode("utf-8")


class AdmissionTest(MoneyTest):
    """What was spent, what is held and the new question together stay within both limits."""

    def test_a_new_question_must_fit_whole(self):
        """At $4.95 of $5, a question of up to $0.50 was once let in."""
        self.spent(d2026_12_26="4.95")
        ticket, why = self.gate().enter("192.0.2.1")
        self.assertIsNone(ticket)
        self.assertEqual(why, public.FULL_DAY)
        self.assertEqual((self.book().spent("2026-12-26"), self.book().open), (49500, {}))

    def test_six_at_once_do_not_share_the_same_money(self):
        """At $4.49 of $5, six questions at once were let in, for up to $3."""
        self.spent(d2026_12_26="4.49")
        gate, found, start = self.gate(), [], threading.Barrier(6)

        def ask(n):
            start.wait()
            found.append(gate.enter(f"192.0.2.{n}"))
        threads = [threading.Thread(target=ask, args=(n,)) for n in range(6)]
        [t.start() for t in threads], [t.join() for t in threads]
        self.assertEqual(len([ticket for ticket, _ in found if ticket]), 1)
        self.assertEqual({why for ticket, why in found if not ticket}, {public.BUSY})   # it may cost less than is held
        book = self.book()
        self.assertEqual(book.spent("2026-12-26") + book.held(), 49900)

    def test_what_fits_exactly_is_let_in(self):
        for spent, whether in (("4.5", True), ("4.5001", False), ("4.4999", True)):
            with self.subTest(spent=spent):
                self.folder = self.folder.with_name("fits" + spent)
                self.spent(d2026_12_26=spent)
                self.assertEqual(bool(self.gate().enter("192.0.2.1")[0]), whether)

    def test_many_small_amounts_add_up_exactly(self):
        """In binary fractions, 45 times $0.10 is not $4.50."""
        gate = self.gate()
        for _ in range(45):
            [ticket] = self.let_in(gate)
            gate.leave(ticket, cost("0.1"))
        self.assertEqual(self.let_in(gate, 2)[1], None)
        self.assertEqual(self.book().spent("2026-12-26"), 45000)

    def test_the_month_has_a_limit_of_its_own(self):
        for spent, why in (("49.5", ""), ("49.51", public.FULL_MONTH)):
            with self.subTest(spent=spent):
                self.folder = self.folder.with_name("month" + spent)
                self.spent(d2026_12_01=spent)
                self.assertEqual(self.gate().enter("192.0.2.1")[1], why)

    def test_all_that_is_held_counts_whatever_its_day(self):
        self.clock = Clock(2026, 12, 26, 23, 59)
        gate = self.gate(per_day=1, per_month=100)
        old = self.let_in(gate, 2)
        self.assertTrue(all(old))
        self.clock.on(minutes=2)
        self.assertEqual(gate.enter("192.0.2.1"), (None, public.BUSY))   # they may still be running, and nobody knows for how long
        gate.leave(old[0], cost("0.3"))
        self.assertTrue(self.let_in(gate)[0])
        self.assertEqual(self.book().days, {"2026-12-26": 3000})   # the day on which it was let in

    def test_the_limits_begin_anew_with_the_day_and_the_month_in_utc(self):
        self.spent(d2026_12_31="4.6", d2026_12_01="45.0")
        self.clock = Clock(2026, 12, 31, 23, 59, 59)
        gate = self.gate()
        self.assertEqual(gate.enter("192.0.2.1")[1], public.FULL_MONTH)
        self.clock.on(seconds=1)
        self.assertEqual(self.clock().date().isoformat(), "2027-01-01")
        [ticket] = self.let_in(gate)
        gate.leave(ticket, cost("0.2"))
        self.assertEqual(self.book().days, {"2026-12-01": 450000, "2026-12-31": 46000, "2027-01-01": 2000})   # nothing is forgotten

    def test_a_question_over_midnight_on_the_last_of_the_month(self):
        self.clock = Clock(2026, 12, 31, 23, 59)
        gate = self.gate()
        [ticket] = self.let_in(gate)
        self.clock.on(minutes=2)
        gate.leave(ticket, cost("0.25"))
        self.assertEqual((self.book().spent("2026-12"), self.book().spent("2027-01")), (2500, 0))

    def test_a_clock_that_goes_back_does_not_give_the_money_again(self):
        self.spent(d2026_12_26="4.9")
        self.clock = Clock(2026, 11, 26, 12)
        gate = self.gate()
        self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
        self.assertIn("2026-12-26: the clock", gate.closed())

    def test_no_question_is_paid_for_unless_the_server_is_told_so(self):
        gate = public.Gate(self.folder, clock=self.clock)
        self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
        self.assertEqual(self.book().open, {})
        self.assertIn("switched off", gate.closed())

    def test_threads(self):
        """Forty threads ask as often as they can; at no moment is there more than $5 spent and held."""
        gate, most, count = self.gate(per_month=5), [], []

        def ask(n):
            chance = random.Random(n)
            for k in range(6):
                ticket, _ = gate.enter(f"192.0.2.{n}")
                if ticket:
                    count.append(1)
                    book = self.book()
                    most.append(book.spent("2026-12-26") + book.held())
                    gate.leave(ticket, agent.Bill(chance.randrange(1, agent.HOLD + 1), True))
        threads = [threading.Thread(target=ask, args=(n,)) for n in range(40)]
        [t.start() for t in threads], [t.join() for t in threads]
        self.assertLessEqual(max(most), 50000)
        self.assertGreaterEqual(len(count), 10)
        self.assertEqual((self.book().open, self.book().paused), ({}, []))
        self.assertLessEqual(self.book().spent("2026-12-26"), 50000)


# What another program does that shares the folder. It says each step, so that a test can kill it.
WORKER = """
import sys, time
from datetime import datetime, timezone
sys.path.insert(0, sys.argv[1])
import agent, public
clock = lambda: datetime(2026, 12, 26, 12, tzinfo=timezone.utc)
gate = public.Gate(sys.argv[2], per_address=10**6, clock=clock, paid=True)
public.PER_MINUTE = 10**6
def say(*what):
    print(*what, flush=True)
say("ready")
sys.stdin.readline()
"""


class ProgramsTest(MoneyTest):
    """Several programs share one folder, and any of them can be killed."""

    def worker(self, program):
        p = subprocess.Popen([sys.executable, "-B", "-c", WORKER + program, str(TOOLS), str(self.folder)], stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8")
        self.addCleanup(lambda: (p.kill(), p.communicate()))
        return p

    def test_programs_share_one_limit(self):
        """Four programs, each trying until nothing is left: ten questions of $0.50 fit into $5."""
        workers = [self.worker("""
end, n = time.monotonic() + 30, 0
while time.monotonic() < end:
    ticket, why = gate.enter("192.0.2.1")
    if ticket:
        n += 1
        time.sleep(0.005)
        gate.leave(ticket, agent.Bill(agent.HOLD, True))
    elif why == public.FULL_DAY:
        break
say(n)
""") for _ in range(4)]
        [w.stdout.readline() for w in workers]
        [(w.stdin.write("go\n"), w.stdin.flush()) for w in workers]
        counts = [int(w.communicate(timeout=60)[0]) for w in workers]
        self.assertEqual(sum(counts), 10, counts)
        book = self.book()
        self.assertEqual((book.days, book.open, book.paused), ({"2026-12-26": 50000}, {}, []))

    def test_programs_lose_no_cost(self):
        """Four programs write as fast as they can, and each cent is there in the end."""
        workers = [self.worker("""
public.ledger.WAIT = 100   # this is about the money, and not about how fast the computer is
for _ in range(40):
    while not (ticket := gate.enter("192.0.2.1")[0]):
        if gate.closed():
            sys.exit(say(gate.closed()))
    gate.leave(ticket, agent.Bill(100, True))
say(gate.closed() or "all")
""") for _ in range(4)]
        [w.stdout.readline() for w in workers]
        [(w.stdin.write("go\n"), w.stdin.flush()) for w in workers]
        self.assertEqual([w.communicate(timeout=120)[0].strip() for w in workers], ["all"] * 4)
        self.assertEqual((self.book().days, self.book().open), ({"2026-12-26": 4 * 40 * 100}, {}))

    def test_questions_at_once_are_counted_over_all_programs(self):
        one, two = self.gate(per_day=50), self.gate(per_day=50)
        tickets = self.let_in(one, 3) + self.let_in(two, 3)
        self.assertTrue(all(tickets))
        self.assertEqual((one.enter("192.0.2.1")[1], two.enter("192.0.2.2")[1]), (public.BUSY, public.BUSY))
        one.leave(tickets[5], cost("0.01"))   # either can settle it, since the file has it
        self.assertTrue(two.enter("192.0.2.2")[0])

    def test_a_pause_holds_for_all_programs(self):
        one, two = self.gate(), self.gate()
        one.leave(self.let_in(one)[0], cost("0.51"))
        self.assertEqual(two.enter("192.0.2.1"), (None, public.RESTING))

    def test_a_program_that_is_killed_leaves_its_ticket(self):
        w = self.worker("ticket, _ = gate.enter('192.0.2.1'); say(ticket); time.sleep(60)")
        w.stdout.readline()
        w.stdin.write("go\n"), w.stdin.flush()
        ticket = w.stdout.readline().strip()
        w.kill(), w.wait()
        self.assertEqual(self.book().open, {ticket: ["2026-12-26", agent.HOLD]})
        gate = self.gate()
        self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
        self.assertIn("without a cost", gate.closed())
        self.assertEqual(self.book().held(), agent.HOLD)   # it still counts

    def test_a_program_killed_at_any_moment_leaves_a_whole_file(self):
        """What it said was settled is there, and at most one question more; nothing is half written."""
        for seed in range(6):
            with self.subTest(seed=seed):
                self.folder = self.folder.with_name(f"killed{seed}")
                w = self.worker("""
n = 0
while True:
    ticket, why = gate.enter("192.0.2.1")
    say("in" if ticket else why)
    gate.leave(ticket, agent.Bill(1, True))
    n += 1
    say(n)
""")
                w.stdout.readline()
                w.stdin.write("go\n"), w.stdin.flush()
                time.sleep(random.Random(seed).uniform(0.02, 0.25))
                w.kill()
                said = w.communicate()[0].split()
                done = max([int(x) for x in said if x.isdecimal()], default=0)
                book = self.book()
                self.assertIn(book.spent("2026-12-26") - done, (0, 1))
                self.assertLessEqual(len(book.open), 1)

    def test_a_lock_that_is_never_given_back_stops_the_questions_and_not_the_server(self):
        gate = self.gate()
        w = self.worker("""
import ledger
with ledger.Ledger(sys.argv[2])._locked():
    say("held")
    time.sleep(60)
""")
        w.stdout.readline()
        w.stdin.write("go\n"), w.stdin.flush()
        w.stdout.readline()
        with mock.patch.object(ledger, "WAIT", 0.2):
            self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
        w.kill(), w.wait()   # the system gives the lock back
        self.assertTrue(self.let_in(gate)[0])


class FileTest(MoneyTest):
    """What is written down, and what is made of a file that is not as it should be."""

    def damaged(self, raw):
        self.folder.mkdir(exist_ok=True)
        (self.folder / ledger.NAME).write_bytes(raw)
        gate = self.gate()
        self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING), raw)
        self.assertTrue(gate.closed())
        self.assertEqual((self.folder / ledger.NAME).read_bytes(), raw)   # it is evidence

    def test_amounts(self):
        self.assertEqual([ledger.units(x) for x in ("0.5", 5, "0.0001", 0.1, "0.00001", "0")], [5000, 50000, 1, 1000, 1, 0])
        self.assertEqual([ledger.dollars(n) for n in (0, 1, 5000, 499999)], ["0.0000", "0.0001", "0.5000", "49.9999"])
        for wrong in ("-0.1", "NaN", "Infinity", "", "five", True, None, "1e12"):
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                ledger.units(wrong)

    def test_a_damaged_file_is_not_an_empty_one(self):
        good = dict(version=2, days={"2026-12-26": "4.9000"}, open={}, paused=[])
        ticket = "0" * 32
        for wrong in (
                b"", b"{", b"\xff\xfe", b"null", b"[]", b"[" * 100_000, json.dumps(good).encode()[:-3],
                b'{"2026-12-26": 4.9, "2026-12-26": 0.1}', b'{"2026-12-26": NaN}', b'{"2026-12-26": -1}', b'{"2026-12-26": "4.9"}',
                b'{"2026-12-26": true}', b'{"2026-13-26": 1}', b'{"yesterday": 1}',
                *(json.dumps({**good, **part}).encode() for part in (
                    {"version": 3}, {"version": True}, {"version": "2"}, {"more": 1}, {"days": []}, {"days": None},
                    {"days": {"2026-12-26": 4.9}}, {"days": {"2026-12-26": "-4.9000"}}, {"days": {"2026-02-30": "1.0000"}},
                    {"days": {"2026-12-26": "4.9"}}, {"open": {"x": {"day": "2026-12-26", "dollars": "0.5000"}}},
                    {"open": {ticket: {"day": "2026-12-26"}}}, {"open": {ticket: {"day": "26", "dollars": "0.5000"}}}, {"open": []},
                    {"open": {ticket: 5}}, {"paused": "yes"}, {"paused": [1]}, {"paused": None}, {"paused": [""]})),
                *(json.dumps({k: v for k, v in good.items() if k != part}).encode() for part in good)):
            with self.subTest(wrong=wrong[:60]):
                self.damaged(wrong)

    def test_a_file_that_is_lost_is_not_an_empty_one(self):
        self.gate().record(dict(at="2026-12-26T12:00:07+00:00", question="q"))
        (self.folder / ledger.NAME).unlink()
        gate = self.gate()
        self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
        self.assertIn("missing", gate.closed())
        self.assertFalse((self.folder / ledger.NAME).exists())

    def test_a_file_that_is_lost_while_the_server_runs(self):
        gate = self.gate()
        [ticket] = self.let_in(gate)
        (self.folder / ledger.NAME).unlink()
        gate.leave(ticket, cost("0.1"))
        self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
        self.assertIn("could not be written down", gate.closed())

    def test_a_folder_that_cannot_be_used_does_not_stop_the_search(self):
        self.folder.write_text("a file, not a folder", encoding="utf-8")
        gate = self.gate()
        self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
        gate.forget()

    def test_the_file_of_the_first_program_is_taken_over_whole(self):
        self.folder.mkdir()
        old = b'{"2026-12-24": 1.2345, "2026-12-26": 0.30000000000000004, "2026-11-30": 2}'
        (self.folder / ledger.NAME).write_bytes(old)
        gate = self.gate()
        self.assertEqual(self.book().days, {"2026-11-30": 20000, "2026-12-24": 12345, "2026-12-26": 3001})   # rounded up
        self.assertEqual((self.folder / "spent.before-1.json").read_bytes(), old)
        self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
        self.assertIn("first program", gate.closed())
        self.gate()
        self.assertEqual(len(self.book().paused), 1)
        self.assertEqual(len(list(self.folder.glob("spent.before-*"))), 1)

    def test_the_first_program_does_not_start_with_this_file(self):
        """It would see neither the tickets nor the pause. This is how it read the file."""
        self.spent(d2026_12_26="1")
        with self.assertRaises(TypeError):
            {k: float(v) for k, v in json.loads((self.folder / ledger.NAME).read_text(encoding="utf-8")).items()}

    def test_nothing_says_who_asked_or_what(self):
        gate = self.gate()
        [ticket] = self.let_in(gate)
        gate.enter("192.0.2.77")
        gate.leave(ticket, UNSURE)
        written = "".join(f.read_text(encoding="utf-8") for f in self.folder.rglob("*") if f.is_file())
        self.assertRegex(ticket, "^[0-9a-f]{32}$")
        self.assertIn(ticket, written)
        self.assertNotIn("192.0.2", written)
        self.assertNotIn("198.51", written)
        self.assertNotIn("12:00", written)

    @unittest.skipIf(os.name == "nt", "Windows has no such permissions")
    def test_only_the_server_can_read_it(self):
        self.gate()
        self.assertEqual({f.stat().st_mode & 0o777 for f in self.folder.iterdir()}, {0o600})


class DiskTest(MoneyTest):
    """The disk fails, at each of the steps in which a file is written."""

    def failing(self, name):
        return mock.patch.object(ledger.os, name, side_effect=OSError(28, "No space left on device"))

    def test_no_money_held_means_no_question(self):
        for step in ("open", "fsync", "replace"):
            with self.subTest(step=step):
                self.folder = self.folder.with_name("disk" + step)
                gate = self.gate()
                before = (self.folder / ledger.NAME).read_bytes()
                with self.failing(step):
                    self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
                self.assertEqual((self.folder / ledger.NAME).read_bytes(), before)
                self.assertTrue(self.let_in(gate)[0])   # nothing was spent, so it can go on

    @unittest.skipIf(os.name == "nt", "Windows does not write a folder to the disk in this way")
    def test_no_ticket_is_left_without_a_question(self):
        """The new file has its name already when the folder cannot be written to the disk."""
        for again in (False, True):
            with self.subTest(again=again):
                self.folder = self.folder.with_name(f"folder{again}")
                gate, real, calls = self.gate(), os.fsync, []

                def fsync(fd):
                    calls.append(fd)
                    if len(calls) == 2 or again and len(calls) > 2:
                        raise OSError(5, "Input/output error")
                    return real(fd)
                with mock.patch.object(ledger.os, "fsync", fsync):
                    self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
                self.assertEqual(len(self.book().open), int(again))
                self.assertEqual(bool(gate.closed()), again)   # what cannot be undone, somebody has to look at

    def test_a_cost_that_cannot_be_written_pauses_and_stays_held(self):
        for step in ("open", "fsync", "replace"):
            with self.subTest(step=step):
                self.folder = self.folder.with_name("settle" + step)
                gate = self.gate()
                [ticket] = self.let_in(gate)
                with self.failing(step):
                    gate.leave(ticket, cost("0.1"))
                self.assertIn("could not be written down", gate.closed())
                self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))   # also when the disk works again
                self.assertEqual(self.book().open, {ticket: ["2026-12-26", agent.HOLD]})
                again = self.gate()   # a new start finds the ticket
                self.assertEqual(again.enter("192.0.2.1"), (None, public.RESTING))
                self.assertIn("without a cost", again.closed())

    def test_a_failure_that_passes_is_written_down_as_a_pause(self):
        gate, real, fails = self.gate(), os.replace, [OSError(5, "Input/output error")]
        [ticket] = self.let_in(gate)

        def replace(*args):
            if fails:
                raise fails.pop()
            return real(*args)
        with mock.patch.object(ledger.os, "replace", replace):
            gate.leave(ticket, cost("0.1"))
        self.assertEqual(gate.broken, "")
        self.assertIn("could not be written down", self.book().paused[0])
        self.assertIn(ticket, self.book().open)


    @unittest.skipUnless(os.name == "nt", "only Windows gives a file to one program at a time")
    def test_a_virus_scanner_that_has_the_file_for_a_moment(self):
        for step in ("open", "replace"):
            with self.subTest(step=step):
                self.folder = self.folder.with_name("scan" + step)
                gate, real, fails = self.gate(), getattr(os, step), [PermissionError(13, "in use")] * 3
                [ticket] = self.let_in(gate)

                def busy(path, *args):
                    if str(path).endswith(ledger.NEW) and fails:
                        raise fails.pop()
                    return real(path, *args)
                with mock.patch.object(ledger.os, step, busy):
                    gate.leave(ticket, cost("0.1"))
                self.assertEqual((fails, gate.closed(), self.book().days, self.book().open), ([], "", {"2026-12-26": 1000}, {}))


class PauseTest(MoneyTest):
    """LogiBot is paused when money is in doubt, and only a person ends that."""

    def assert_paused(self, why):
        """Now, after a new start, tomorrow and next month."""
        self.assertIn("LogiBot is paused", self.window.getvalue())
        for much in ({}, dict(days=1), dict(days=31), dict(days=366)):
            self.clock.on(**much)
            gate = self.gate()
            self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING), much)
            self.assertIn(why, gate.closed())

    def test_a_question_that_cost_more_than_was_held(self):
        gate = self.gate()
        gate.leave(self.let_in(gate)[0], cost("3.21"))
        self.assertEqual((self.book().days, self.book().open), ({"2026-12-26": 32100}, {}))   # all of it is written down
        self.assert_paused("$3.2100, more than was held")

    def test_a_question_that_cost_as_much_as_was_held(self):
        gate = self.gate()
        gate.leave(self.let_in(gate)[0], cost("0.5"))
        self.assertEqual(gate.closed(), "")

    def test_a_question_of_unknown_cost(self):
        gate = self.gate()
        [ticket] = self.let_in(gate)
        gate.leave(ticket, agent.Bill(7000, False, "the program broke off"))   # $0.70 were seen already
        self.assertEqual((self.book().days, self.book().open), ({}, {ticket: ["2026-12-26", 7000]}))
        self.assert_paused("nobody knows what a question has cost")
        self.assertEqual(self.book().held(), 7000)

    def test_a_ticket_that_an_earlier_run_has_left(self):
        gate = self.gate()
        self.assertTrue(self.let_in(gate)[0])
        with contextlib.redirect_stderr(self.window):
            public.tell("LogiBot is paused")   # nobody was there to say it
        self.assert_paused("without a cost")

    def test_the_questions_under_way_are_still_settled(self):
        gate = self.gate()
        a, b, c = self.let_in(gate, 3)
        gate.leave(a, UNSURE)
        gate.leave(b, cost("0.02"))
        gate.leave(c, cost("0.6"))
        self.assertEqual((self.book().days, list(self.book().open)), ({"2026-12-26": 6200}, [a]))
        self.assertEqual(len(self.book().paused), 2)

    def test_a_question_is_settled_once(self):
        gate = self.gate()
        [ticket] = self.let_in(gate)
        gate.leave(ticket, cost("0.2"))
        gate.leave(ticket, agent.NOTHING)
        self.assertEqual((self.book().days, self.book().open), ({"2026-12-26": 2000}, {}))   # neither twice nor given back
        self.assertIn("no ticket", gate.closed())

    def test_a_question_that_was_settled_while_it_was_answered(self):
        """Its cost is not known before it is over. So its ticket comes back, on its own day."""
        for bill in (cost("1.2"), agent.Bill(12000, False, "it broke off")):
            with self.subTest(bill=bill):
                self.folder, self.clock = self.folder.with_name(f"early{bill.sure}"), Clock(2026, 12, 26, 23, 59)
                gate = self.gate()
                [ticket] = self.let_in(gate)
                self.assertEqual(self.command("settle", ticket, "0.5")[0], 0)
                self.clock.on(minutes=2)
                gate.leave(ticket, bill)
                self.assertEqual((self.book().days, self.book().open), ({"2026-12-26": 5000}, {ticket: ["2026-12-26", 12000]}))
                self.assert_paused("$1.2000 in all")
                self.assertEqual(self.command("resume", "--today", "0", "--month", "0")[0], 2)
                self.assertIn("settle them first", self.window.getvalue())

    def test_nothing_was_sent(self):
        gate = self.gate()
        gate.leave(self.let_in(gate)[0], agent.NOTHING)
        self.assertEqual((self.book().spent("2026"), self.book().open, gate.closed()), (0, {}, ""))


class CommandTest(MoneyTest):
    """What a person can do, and what the commands do not let pass."""

    def paused(self):
        gate = self.gate()
        a, b = self.let_in(gate, 2)
        gate.leave(a, cost("0.6"))
        gate.leave(b, UNSURE)
        return gate, b

    def test_the_way_back(self):
        gate, ticket = self.paused()
        code, said = self.command("status")
        self.assertEqual(code, 1)
        for part in ("$0.6000", ticket, "PAUSED", "more than was held"):
            self.assertIn(part, said)
        self.assertEqual(self.command("resume", "--today", "0.7", "--month", "0.7")[0], 2)
        self.assertIn("settle them first", self.window.getvalue())
        self.assertEqual(self.command("settle", ticket, "0.08")[0], 0)
        self.assertEqual(self.command("settle", ticket, "0.08")[0], 2)   # once
        self.assertEqual(self.command("resume", "--today", "0.7", "--month", "0.9")[0], 2)
        self.assertIn("add $0.0200", self.window.getvalue())
        self.assertEqual(self.command("add", "2026-12-26", "0.02")[0], 0)
        self.assertEqual(self.command("resume", "--today", "0.7", "--month", "0.9")[0], 2)
        self.assertEqual(self.command("add", "2026-12-03", "0.2")[0], 0)
        self.assertEqual((gate.enter("192.0.2.1"), self.command("status")[0]), ((None, public.RESTING), 1))   # paused still
        code, said = self.command("resume", "--today", "0.7", "--month", "0.9")
        self.assertEqual(code, 0, said)
        self.assertIn("more than was held", said.split("Ended:")[1])   # so that no reason is overlooked
        self.assertEqual(self.book().days, {"2026-12-03": 2000, "2026-12-26": 7000})
        self.assertTrue(self.let_in(gate)[0])   # the server need not be started again
        log = (self.folder / ledger.LOG).read_text(encoding="utf-8")
        self.assertEqual([line.split()[1] for line in log.splitlines()], ["settle", "add", "add", "resume"])
        self.assertIn("more than was held", log)

    def test_what_was_spent_never_becomes_less(self):
        self.spent(d2026_12_26="4")
        for wrong in (("add", "2026-12-26", "-1.0"), ("add", "2026-12-27", "1.0"), ("settle", "0" * 32, "0.0"),
                      ("add", "2026-12-26", "50"), ("move", "2026-12-26", "2026-11-30"), ("move", "2026-12-27", "2026-12-26"),
                      ("new", "--today", "0", "--month", "0"), ("resume", "--today", "2", "--month", "1")):
            with self.subTest(wrong=wrong):
                try:
                    self.assertEqual(self.command(*wrong)[0], 2)
                except SystemExit as end:   # the command line is refused
                    self.assertEqual(end.code, 2)
        self.assertEqual(self.book().days, {"2026-12-26": 40000})

    def test_a_clock_that_was_ahead(self):
        """Nothing is let in until a person has put right on which day the money was spent."""
        self.clock = Clock(2027, 12, 26, 12)
        gate = self.gate()
        a, b = self.let_in(gate, 2)
        gate.leave(a, cost("0.2"))
        gate.leave(b, UNSURE)
        self.clock.time = datetime(2026, 12, 26, 12, tzinfo=timezone.utc)
        code, said = self.command("status")
        self.assertEqual((code, "2027-12-26: the clock" in said, "2027-12-26: the clock" in gate.closed()), (1, True, True))
        self.assertEqual(self.command("settle", b, "0.3")[0], 0)
        self.assertEqual(self.command("resume", "--today", "0", "--month", "0")[0], 2)
        for to in ("2027-12-25", "2027-12-26"):
            self.assertEqual(self.command("move", "2027-12-26", to)[0], 2)
        self.assertEqual(self.command("move", "2027-12-26", "2026-12-26")[0], 0)
        self.assertEqual(self.book().days, {"2026-12-26": 5000})
        self.assertEqual(self.command("resume", "--today", "0.5", "--month", "0.5")[0], 0)
        self.assertEqual((self.command("status")[0], gate.closed()), (0, ""))
        self.assertTrue(self.let_in(gate)[0])

    def test_a_ticket_of_a_day_that_has_not_come(self):
        self.clock = Clock(2027, 12, 26, 12)
        [ticket] = self.let_in(self.gate())
        self.clock.time = datetime(2026, 12, 26, 12, tzinfo=timezone.utc)
        self.assertEqual(self.command("move", "2027-12-26", "2026-12-25")[0], 0)
        self.assertEqual((self.book().days, self.book().open), ({}, {ticket: ["2026-12-25", agent.HOLD]}))

    def test_a_pause_by_hand(self):
        gate = self.gate()
        self.assertEqual(self.command("pause", "the bill is being checked")[0], 0)
        self.assertEqual(gate.enter("192.0.2.1"), (None, public.RESTING))
        self.assertEqual(self.command("resume", "--today", "0", "--month", "0")[0], 0)
        self.assertTrue(self.let_in(gate)[0])

    def test_a_new_file_for_a_damaged_one(self):
        self.folder.mkdir()
        (self.folder / ledger.NAME).write_bytes(b"{broken")
        self.assertEqual(self.command("status")[0], 2)
        self.assertEqual(self.command("new", "--today", "1.5", "--month", "20")[0], 0)
        self.assertEqual(self.command("status")[0], 1)   # it begins with a pause
        self.assertEqual(self.book().days, {"2026-12-01": 185000, "2026-12-26": 15000})
        self.assertEqual((self.folder / "spent.damaged-1.json").read_bytes(), b"{broken")
        self.assertEqual(self.gate().enter("192.0.2.1"), (None, public.RESTING))
        self.assertEqual(self.command("resume", "--today", "1.5", "--month", "20")[0], 0)
        self.assertTrue(self.let_in(self.gate())[0])

    def test_what_was_done_is_not_called_a_failure(self):
        """The log cannot be written; who does the same again would add the money twice."""
        self.spent(d2026_12_26="1")
        (self.folder / ledger.LOG).mkdir()
        self.assertEqual(self.command("add", "2026-12-26", "0.5")[0], 0)
        self.assertIn("this was done", self.window.getvalue())
        self.assertEqual(self.book().days, {"2026-12-26": 15000})

    def test_a_command_of_another_user_changes_nothing(self):
        self.spent(d2026_12_26="1")
        before = (self.folder / ledger.NAME).read_bytes()
        with mock.patch.object(ledger.os, "geteuid", lambda: 4321, create=True):
            self.assertEqual(self.command("add", "2026-12-26", "1.0")[0], 2)
            self.assertEqual(self.command("status")[0], 0)
        self.assertIn("runuser -u logibot", self.window.getvalue())
        self.assertEqual((self.folder / ledger.NAME).read_bytes(), before)

    def test_it_runs_alone(self):
        """As a program of its own, with the clock of the computer."""
        self.gate()
        run = [sys.executable, "-B", str(TOOLS / "ledger.py"), "--data", str(self.folder)]
        self.assertEqual(subprocess.run([*run, "pause", "a trial — “test”"], capture_output=True).returncode, 0)
        said = subprocess.run([*run, "status"], capture_output=True)
        self.assertEqual(said.returncode, 1)
        self.assertIn(f"{datetime.now(timezone.utc).date()}: a trial — “test”", said.stdout.decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
