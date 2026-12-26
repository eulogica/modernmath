"""Tests of what a question of LogiBot is said to have cost (tools/logibot/agent.py), and of what the
public server makes of it (server.py): that nothing which may cost money is sent twice, that a cost
is believed only if it is that of the whole answer, that nothing is sent for a question that was
not let in, and that the search works whatever happens to the money.

No test calls Claude. The conversations run against the stand-in of test_logibot.py, on this computer,
with the real client; they are left out where the Python package anthropic is not installed.

  python3 -m unittest discover -s latex/tools/tests -p 'test_logibot_bill.py'
"""
import contextlib
import http.client
import io
import json
import os
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace as Event
from unittest import mock

import test_logibot as base

TOOLS = Path(__file__).resolve().parents[3] / "tools" / "logibot"
sys.path.insert(0, str(TOOLS))

import agent  # noqa: E402
import ledger  # noqa: E402
import public  # noqa: E402
import server  # noqa: E402

HELD = agent.Bill(agent.HOLD, True)   # it is over, and it cannot have cost more than was held


def usage(cents, tokens=0, currency="USD"):
    return Event(list_cost=Event(amount=cents, currency=currency), output_tokens=tokens)


def says(cents, tokens=0, **more):
    return Event(type="session.usage", usage=usage(cents, tokens, **more))


def idle(why="end_turn", *calls):
    return Event(type="session.status_idle", stop_reason=Event(type=why, event_ids=list(calls)))


def request(tokens, used=900):
    """The end of a request to the model."""
    return Event(type="span.model_request_end", model_usage=Event(
        input_tokens=used, output_tokens=tokens, cache_creation_input_tokens=0, cache_read_input_tokens=0))


SPEAKS, RUNS, STOP = Event(type="agent.message"), Event(type="session.status_running"), Event(type="user.interrupt")


class MeterTest(unittest.TestCase):
    """Which readings of the cost are believed. It needs no client."""

    def bill(self, *events, meter=None, whole=True):
        meter = meter or agent.Meter()
        meter.begin()
        for e in events:
            meter.take(e)
        return meter.bill(whole)

    def assert_unsure(self, bill, why, least=agent.HOLD):
        self.assertEqual((bill.sure, bill.cost), (False, least), bill)
        self.assertIn(why, bill.why)

    def test_a_reading_right_before_the_end(self):
        self.assertEqual(self.bill(RUNS, SPEAKS, says("7", 90), idle()), agent.Bill(750, True))   # 7 cents may be 7.5

    def test_only_what_is_new_belongs_to_a_later_question(self):
        meter = agent.Meter()
        found = [self.bill(RUNS, SPEAKS, says(str(c), t), idle(), meter=meter) for c, t in ((7, 90), (12, 150), (12, 160), (49, 900))]
        self.assertEqual([b.cost for b in found], [750, 550, 50, 3750])
        self.assertTrue(all(b.sure for b in found))

    def test_more_than_was_held_is_told_in_full(self):
        self.assertEqual(self.bill(SPEAKS, says("734", 9), idle("budget_reached")), agent.Bill(73450, True))

    def test_a_reading_that_is_not_that_of_the_end(self):
        for why, events in (
                ("no cost", (SPEAKS, idle())),
                ("no cost", (says("7", 90), SPEAKS, idle())),   # it went on after the reading
                ("no cost", (says("7", 90), RUNS, idle())),
                ("no cost", (SPEAKS, says("0", 0), idle())),   # it says the same as before the answer
                ("come to its end", (SPEAKS, says("7", 90))),
                ("come to its end", (SPEAKS, says("7", 90), idle("requires_action", "a")))):
            with self.subTest(events=events):
                self.assert_unsure(self.bill(*events), why)

    def test_a_cost_that_goes_down(self):
        meter = agent.Meter()
        self.bill(SPEAKS, says("30", 90), idle(), meter=meter)
        self.assert_unsure(self.bill(SPEAKS, says("29", 120), idle(), meter=meter), "went down")
        self.assert_unsure(self.bill(SPEAKS, says("9", 90), SPEAKS, says("8", 95), idle()), "went down")
        self.assert_unsure(self.bill(SPEAKS, says("80", 90), SPEAKS, says("8", 95), idle()), "went down", least=8050)   # the most is held
        meter = agent.Meter()
        self.bill(SPEAKS, says("30", 90), idle(), meter=meter)
        self.assert_unsure(self.bill(SPEAKS, says("31", 80), idle(), meter=meter), "went down")

    def test_a_reading_that_is_an_old_one(self):
        """It is not believed at the end if it was there before the last work, or lacks a request."""
        look = says("40", 50), idle("requires_action", "a"), Event(type="user.custom_tool_result", custom_tool_use_id="a"), RUNS
        for name, events, seen in (
                ("the same again", (SPEAKS, *look, SPEAKS, says("40", 50), idle()), 4050),
                ("the same after a request without words", (SPEAKS, *look, request(30), says("40", 50), idle("refusal")), 4050),
                ("one request of three is missing", (request(50), *look, request(30), request(20), says("45", 80), idle()), 4050),
                ("a request is missing at the first pause", (request(50), request(9), says("40", 50), idle()), 50)):
            with self.subTest(name):
                self.assert_unsure(self.bill(*events), "no cost", least=max(agent.HOLD, seen))
        self.assert_unsure(self.bill(SPEAKS, says("9", 90), SPEAKS, says("9", 40), idle()), "went down")
        whole = request(50), *look, request(30), request(20), says("40", 100), idle()   # not a cent more, and yet all is there
        self.assertEqual(self.bill(*whole), agent.Bill(4050, True))
        meter = agent.Meter()
        self.bill(request(50), says("3", 50), idle(), meter=meter)   # the tokens of the earlier questions count, too
        self.assert_unsure(self.bill(request(30), says("4", 70), idle(), meter=meter), "no cost")

    def test_a_request_that_failed_and_used_nothing(self):
        self.assertEqual(self.bill(RUNS, request(0, used=0), says("0", 0), idle("retries_exhausted")), agent.Bill(50, True))
        self.assert_unsure(self.bill(RUNS, request(0), says("0", 0), idle("retries_exhausted")), "no cost")

    def test_a_cost_that_makes_no_sense(self):
        for wrong in ("7.5", "-7", "", "NaN", "1e3", "٧", 7, 7.0, True, None, "9" * 10):
            with self.subTest(wrong=wrong):
                self.assert_unsure(self.bill(SPEAKS, says(wrong, 90), idle()), "makes no sense")
        self.assert_unsure(self.bill(SPEAKS, says("7", 90, currency="EUR"), idle()), "makes no sense")
        for wrong in (-1, "90", 9.5, True):
            self.assert_unsure(self.bill(SPEAKS, says("7", wrong), idle()), "makes no sense")
        for nothing in (Event(list_cost=None, output_tokens=5), Event(), None):
            self.assert_unsure(self.bill(SPEAKS, Event(type="session.usage", usage=nothing), idle()), "no cost")

    def test_an_answer_that_was_broken_off(self):
        """What the last request had cost when it was stopped may be missing from the reading."""
        self.assert_unsure(self.bill(SPEAKS, STOP, says("7", 90), idle(), whole=False), "in the middle")
        self.assert_unsure(self.bill(SPEAKS, STOP, says("61", 90), idle(), whole=False), "in the middle", least=6150)
        for after in ((), (STOP,)):   # it came to its end by itself, too late for the reader
            self.assertEqual(self.bill(SPEAKS, says("7", 90), idle(), *after, whole=False), HELD)
            self.assertEqual(self.bill(SPEAKS, says("61", 90), idle(), *after, whole=False), agent.Bill(6150, True))

    def test_who_waits_for_a_result_does_nothing_after_a_stop(self):
        call = Event(type="agent.custom_tool_use", id="a")
        result = Event(type="user.custom_tool_result", custom_tool_use_id="a")
        wait = says("3", 40), idle("requires_action", "a")
        self.assertEqual(self.bill(call, *wait, STOP, whole=False), HELD)
        # The result came before the pause for it. So the session goes on, and the stop is not its end.
        self.assert_unsure(self.bill(call, result, *wait, STOP, whole=False), "come to its end")
        self.assert_unsure(self.bill(call, *wait, result, STOP, whole=False), "come to its end")
        self.assert_unsure(self.bill(call, result, *wait, RUNS, STOP, says("5", 60), idle(), whole=False), "in the middle")


@unittest.skipUnless(base.HAS_CLIENT, "needs the Python package anthropic")
class BillTest(unittest.TestCase):
    """Whole conversations with the stand-in, and what goes wrong on the way."""

    def setUp(self):
        for name, value in dict(REST=1.5, ENDING=1.2, LOOKS=(0, 0.1), SILENCE=2, AGAIN=5).items():
            change = mock.patch.object(agent, name, value)
            change.start()
            self.addCleanup(change.stop)

    def talk(self, **how):
        self.service = base.Service(**how)
        self.addCleanup(self.service.close)
        return agent.Conversation(self.service.client(timeout=1), {"agent": "agent_1", "environment_id": "env_1"}, base.small())

    def ask(self, talk, question="q"):
        """(the last event, the bill)."""
        return list(talk.ask(question))[-1], talk.bill

    def test_the_questions_of_a_conversation(self):
        talk = self.talk(cents=(3, 4))
        self.assertEqual([self.ask(talk)[1] for _ in range(3)], [agent.Bill(750, True)] * 3)
        self.assertEqual((talk.dollars, self.service.asked.count("create")), (0.21, 1))

    def test_a_question_that_costs_less_than_a_cent(self):
        talk = self.talk(cents=(0, 0))
        self.assertEqual([self.ask(talk)[1] for _ in range(2)], [agent.Bill(50, True)] * 2)

    def test_more_than_the_limit_of_the_conversation(self):
        talk = self.talk(cents=(45, 60), ends="budget_reached")
        last, bill = self.ask(talk)
        self.assertIn("reached its limit", last["text"])
        self.assertEqual(bill, agent.Bill(10550, True))
        self.service.ends, self.service.cents = "end_turn", (1, 1)
        self.assertEqual(self.ask(talk)[1], agent.Bill(250, True))   # another session, counted from nothing
        self.assertEqual((self.service.asked.count("create"), talk.dollars), (2, 1.07))

    def test_a_cost_that_comes_late_or_not_at_all(self):
        stale = {"list_cost": {"amount": "0", "currency": "USD"}, "output_tokens": 0}
        for name, change, sure in (
                ("not in the events", lambda u, event: None if event else u, True),
                ("old in the events", lambda u, event: stale if event else u, True),
                ("nowhere", lambda u, event: None if event else {}, False),
                ("old everywhere", lambda u, event: stale, False)):
            with self.subTest(name):
                talk = self.talk(usage=change)
                last, bill = self.ask(talk)
                self.assertEqual((last["type"], bill.sure, bill.cost), ("answer", sure, agent.HOLD), bill)
                self.assertEqual(talk.session is None, not sure)   # the next question starts anew

    def test_a_cost_that_is_that_of_the_lookup(self):
        """All readings, or only those of the events, stay as they were before the last request."""
        for name, real, everywhere in (("it was cheap", (3, 4), True), ("it was dear", (40, 30), True), ("only the events", (40, 30), False)):
            with self.subTest(name):
                first = []

                def old(u, event):
                    if u["output_tokens"]:
                        first.append(u)
                    return first[0] if first and (event or everywhere) else u
                bill = self.ask(self.talk(cents=real, usage=old))[1]
                self.assertEqual(bill, agent.Bill(7050, True) if not everywhere else agent.Bill(agent.HOLD, False, bill.why), bill)

    def test_a_cost_that_goes_down_or_makes_no_sense(self):
        def down(u, event):
            return {**u, "list_cost": {**u["list_cost"], "amount": "5" if u["list_cost"]["amount"] != "7" else "7"}}
        talk = self.talk(usage=down)
        self.assertTrue(self.ask(talk)[1].sure)
        self.assertFalse(self.ask(talk)[1].sure)
        for wrong in ("0.07", "seven", -7, [7]):
            with self.subTest(wrong=wrong):
                bill = self.ask(self.talk(usage=lambda u, event: {**u, "list_cost": {"amount": wrong, "currency": "USD"}}))[1]
                self.assertEqual((bill.sure, bill.cost), (False, agent.HOLD))

    def test_a_new_session_that_may_have_begun(self):
        """It is asked for once, and its cost is not known."""
        for fault in ("lost", "gone", "slow", 408, 409, 500, 503, 529):
            with self.subTest(fault=fault):
                last, bill = self.ask(self.talk(faults={"create": [fault]}))
                self.assertEqual((last["type"], bill.sure, bill.cost), ("error", False, agent.HOLD))
                self.assertEqual(self.service.asked, ["create"])

    def test_a_question_that_may_have_arrived(self):
        """It is sent once. If the history has it, it is stopped at its lookup; otherwise nobody knows."""
        for fault, sure in (("lost", True), ("slow", True), ("gone", False), (500, False), (409, False), (529, False)):
            with self.subTest(fault=fault):
                talk = self.talk(faults={"message": [fault]})
                last, bill = self.ask(talk)
                self.assertEqual((last["type"], bill.sure, bill.cost), ("error", sure, agent.HOLD), bill)
                self.assertEqual((self.service.asked.count("message"), self.service.sent[-1]["type"]), (1, "user.interrupt"))
                self.assertEqual(self.ask(talk)[0]["type"], "answer")
                self.assertEqual(self.service.asked.count("create"), 2)   # in another session

    def test_what_was_refused_costs_nothing(self):
        for kind in ("create", "message"):
            for fault in (400, 401, 402, 403, 404, 413, 422, 429):
                with self.subTest(kind=kind, fault=fault):
                    talk = self.talk(faults={kind: [fault]})
                    last, bill = self.ask(talk)
                    self.assertEqual((last["type"], bill, self.service.asked.count(kind)), ("error", agent.NOTHING, 1))
                    self.assertEqual(self.ask(talk)[1], agent.Bill(750, True))
                    self.assertEqual(self.service.asked.count("create"), 2 if kind == "create" else 1)

    def test_an_anthropic_that_is_not_reached_costs_nothing(self):
        talk = self.talk()
        self.service.close()
        last, bill = self.ask(talk)
        self.assertEqual((last["type"], bill), ("error", agent.NOTHING))

    def test_the_result_of_a_lookup_can_be_sent_again(self):
        for fault in ("lost", "gone", 500):
            with self.subTest(fault=fault):
                last, bill = self.ask(self.talk(faults={"result": [fault]}))
                self.assertEqual((last["type"], bill), ("answer", agent.Bill(750, True)))   # and it counts once
                self.assertEqual((self.service.asked.count("result"), self.service.asked.count("message")), (2, 1))

    def test_a_stream_that_breaks(self):
        last, bill = self.ask(self.talk(breaks=True, faults={"history": [500]}))
        self.assertEqual((last["type"], bill), ("answer", agent.Bill(750, True)))
        self.assertEqual(self.service.asked.count("message"), 1)
        last, bill = self.ask(self.talk(faults={"stream": [500] * 3}))   # it never opened, so nothing was sent
        self.assertEqual((last["type"], bill, self.service.asked.count("message")), ("error", agent.NOTHING, 0))

    def test_a_reader_who_leaves(self):
        for after in ("conversation begun", "step", "draft"):
            with self.subTest(after=after):
                talk = self.talk()
                with contextlib.closing(talk.ask("q")) as events:
                    for event in events:
                        if after == event["type"] or after == "conversation begun":
                            break
                self.assertEqual((talk.bill, talk.session), (HELD, None))

    def test_an_answer_that_takes_too_long(self):
        """What it costs is known if it ends by itself, or is at a lookup when it is given up."""
        for ends, patience, sure, stopped in (
                ("late", 0.5, True, 0), ("end_turn", 0, True, 1), ("never", 0.5, False, 1), ("deaf", 0.5, False, 1)):
            with self.subTest(ends=ends), mock.patch.multiple(agent, PATIENCE=patience, SILENCE=0.5):
                last, bill = self.ask(self.talk(ends=ends))
                self.assertIn("too long", last["text"])
                self.assertEqual((bill.sure, bill.cost), (sure, agent.HOLD), bill)
                self.assertEqual(self.service.asked.count("interrupt"), stopped)

    def test_a_stream_with_nothing_but_signs_of_life(self):
        with mock.patch.multiple(agent, PATIENCE=0.5, REST=0):
            start = time.monotonic()
            last, bill = self.ask(self.talk(ends="deaf", pings=True))
        self.assertLess(time.monotonic() - start, 6)
        self.assertIn("too long", last["text"])
        self.assertFalse(bill.sure)
        self.assertEqual(self.ask(self.talk(pings=True)), (mock.ANY, agent.Bill(750, True)))

    def test_a_session_that_is_terminated(self):
        talk = self.talk(ends="terminated")
        self.assertEqual(self.ask(talk)[1], HELD)   # the session says it, and no event does
        self.assertIsNone(talk.session)

    def test_a_fault_of_the_program_leaves_the_cost_open(self):
        talk = self.talk()
        with mock.patch.object(talk, "_reckon", side_effect=RuntimeError), self.assertRaises(RuntimeError):
            self.ask(talk)
        self.assertEqual(talk.bill, agent.UNKNOWN)


class ServerCase(unittest.TestCase):
    """A public server in this program."""
    ORIGIN = "https://ask.example.org"

    def start(self, spent="0", connect=lambda: (None, {}), talk=base.Talk, **how):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        site, self.data = Path(folder.name) / "site", Path(folder.name) / "data"
        (site / "search").mkdir(parents=True)
        (site / "search" / "search.js").write_text("// the search", encoding="utf-8")
        self.window = io.StringIO()
        said = contextlib.redirect_stderr(self.window)
        said.__enter__()
        self.addCleanup(said.__exit__, None, None, None)
        today = public.now().date().isoformat()
        ledger.Ledger(self.data).begin(today)
        with ledger.Ledger(self.data).change() as book:
            book.add(today, ledger.units(spent))
        self.today, self.connected, self.asked = today, [], []
        case = self

        class Told(talk):
            def ask(self, question):
                case.asked.append((question, case.book()))
                yield from super().ask(question)

        def connected():
            self.connected.append(1)
            return connect()
        change = mock.patch.object(agent, "Conversation", talk if talk is agent.Conversation else Told)
        change.start()
        self.addCleanup(change.stop)
        self.gate = public.Gate(self.data, **{"paid": True, **how})
        self.pilot = server.Pilot(base.small(), 0, site, connected, self.gate, self.ORIGIN)
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.handler(self.pilot))
        threading.Thread(target=self.httpd.serve_forever, args=(0.05,), daemon=True).start()
        self.addCleanup(self.httpd.server_close)
        self.addCleanup(self.httpd.shutdown)

    def book(self):
        return ledger.Ledger(self.data).read()

    def request(self, method, path, body=None):
        c = http.client.HTTPConnection("127.0.0.1", self.httpd.server_address[1], timeout=20)
        self.addCleanup(c.close)
        c.request(method, path, None if body is None else json.dumps(body),
                  {"Content-Type": "application/json", "Host": "ask.example.org", "Origin": self.ORIGIN, "X-Forwarded-For": "192.0.2.1"})
        return c.getresponse()

    def ask(self, question="q", conversation=None):
        body = self.request("POST", "/logibot/ask", {"question": question, "conversation": conversation}).read().decode("utf-8")
        return [json.loads(line) for line in body.splitlines()]

    def assert_search_alone(self):
        """The page and its search are there, a question is refused, and nothing was done for it."""
        self.assertEqual(self.ask(), [{"type": "error", "text": public.RESTING}])
        for path in ("/logibot/", "/logibot/privacy", "/search/search.js"):
            self.assertEqual(self.request("GET", path).status, 200, path)
        status = json.loads(self.request("GET", "/logibot/status").read())
        self.assertEqual((status["ready"], status["why"]), (False, public.RESTING))   # and no detail for the reader


class PublicMoneyTest(ServerCase):
    def test_money_is_held_before_anything_is_sent(self):
        self.start()
        self.assertEqual(self.ask()[-1]["type"], "answer")
        [(_, then)] = self.asked
        self.assertEqual((list(then.open.values()), then.spent(self.today)), ([[self.today, agent.HOLD]], 0))
        self.assertEqual((self.book().open, self.book().days), ({}, {self.today: 2500}))

    def test_nothing_is_sent_for_a_question_that_does_not_fit(self):
        self.start(spent="4.95")
        self.assertEqual(self.ask(), [{"type": "error", "text": public.FULL_DAY}])
        self.assertEqual((self.connected, self.asked, self.pilot.conversations), ([], [], {}))
        self.assertEqual(self.request("GET", "/search/search.js").read(), b"// the search")

    def test_without_the_switch_there_is_the_search_alone(self):
        self.start(paid=False)
        self.assert_search_alone()
        self.assertEqual((self.connected, self.asked, self.book().open), ([], [], {}))

    def test_a_pause_leaves_the_search(self):
        self.start()
        with ledger.Ledger(self.data).change() as book:
            book.pause(self.today, "somebody has to look")
        self.assert_search_alone()
        self.assertEqual((self.connected, self.asked), ([], []))

    def test_a_damaged_file_leaves_the_search(self):
        self.start()
        (self.data / ledger.NAME).write_text("{", encoding="utf-8")
        self.assert_search_alone()

    def test_an_old_conversation_does_not_get_around_a_pause(self):
        self.start()
        name = self.ask()[0]["id"]
        with ledger.Ledger(self.data).change() as book:
            book.pause(self.today, "somebody has to look")
        self.assertEqual(self.ask(conversation=name), [{"type": "error", "text": public.RESTING}])
        self.assertEqual(len(self.asked), 1)

    def test_a_pause_that_comes_after_a_question_was_let_in(self):
        self.start()
        real = self.gate.enter

        def enter(address):
            found = real(address)
            with ledger.Ledger(self.data).change() as book:
                book.pause(self.today, "somebody has to look")
            return found
        with mock.patch.object(self.gate, "enter", enter):
            self.assertEqual(self.ask()[-1]["text"], public.RESTING)
        self.assertEqual((self.asked, self.book().open, self.book().spent(self.today)), ([], {}, 0))

    def test_a_reader_who_leaves_is_answered_to_the_end(self):
        go = threading.Event()

        class Slow(base.Talk):
            def ask(self, question):
                self.bill = HELD   # what it costs if it is broken off
                yield {"type": "step", "text": "Searching"}
                go.wait(10)
                for _ in range(10):   # the server notices with the second or third that nobody reads them
                    yield {"type": "draft", "text": "Let me see."}
                    time.sleep(0.02)
                yield from super().ask(question)
        self.start(talk=Slow)
        with self.request("POST", "/logibot/ask", {"question": "q"}) as reader:
            self.assertIn(b"conversation", reader.readline())
        self.assertEqual(len(self.book().open), 1)
        go.set()
        self.pilot.finish(10)
        self.assertEqual((self.book().open, self.book().days, self.book().paused), ({}, {self.today: 2500}, []))
        self.assertIn("LogiBot is being started again", self.ask()[-1]["text"])   # finish() takes no more

    def test_a_record_that_cannot_be_written_does_not_lose_the_cost(self):
        self.start()
        (self.data / "questions").write_text("", encoding="utf-8")
        self.assertEqual(self.ask()[-1]["type"], "answer")
        self.assertEqual((self.book().open, self.book().days), ({}, {self.today: 2500}))
        self.assertIn("not recorded", self.window.getvalue())

    def test_what_is_promised_to_readers_does_not_depend_on_the_money(self):
        """Old questions and conversations are deleted, also if LogiBot is switched off or paused."""
        for paid in (False, True):
            with self.subTest(paid=paid):
                gone, old = [], Event(id="sesn_1", metadata={"host": "ask.example.org"}, status="idle")
                sessions = Event(list=lambda **how: [old], delete=gone.append)
                client = Event(beta=Event(sessions=sessions), with_options=lambda **how: client)
                self.start(connect=lambda: (client, {"agent": "a"}), paid=paid)
                with ledger.Ledger(self.data).change() as book:
                    book.pause(self.today, "somebody has to look")
                (self.data / "questions").mkdir()
                for day in ("2020-01-01", self.today):
                    (self.data / "questions" / f"{day}.jsonl").write_text("{}", encoding="utf-8")
                self.assertEqual((self.pilot.forget(), gone), (1, ["sesn_1"]))
                self.assertEqual([f.stem for f in (self.data / "questions").iterdir()], [self.today])

    def test_a_question_with_half_a_character(self):
        self.start()
        self.assertEqual(self.request("POST", "/logibot/ask", {"question": "\ud800"}).status, 400)
        self.assertEqual(self.asked, [])

    def test_the_switch(self):
        for value, paid in (("1", True), ("0", False), ("", False), ("true", False), ("yes", False), (" 1", False), (None, False)):
            with self.subTest(value=value), tempfile.TemporaryDirectory() as folder:
                environment = {k: v for k, v in os.environ.items() if k != server.SWITCH} | ({} if value is None else {server.SWITCH: value})
                with mock.patch.dict(os.environ, environment, clear=True), mock.patch.object(server.lib.Library, "open", lambda _: base.small()), \
                        mock.patch.object(server, "ThreadingHTTPServer", side_effect=KeyboardInterrupt), \
                        mock.patch.object(public, "Gate", wraps=public.Gate) as gate, mock.patch.object(server, "handler"), \
                        mock.patch.object(sys, "stdout", io.TextIOWrapper(io.BytesIO())), self.assertRaises(KeyboardInterrupt):
                    server.main(["--public", self.ORIGIN, "--search", folder, "--data", str(Path(folder, "data"))])
                self.assertIs(gate.call_args.kwargs["paid"], paid)


@unittest.skipUnless(base.HAS_CLIENT, "needs the Python package anthropic")
class WholeWayTest(ServerCase):
    """The public server, the real client and the stand-in together."""

    def begin(self, spent="0", **how):
        self.service = base.Service(**how)
        self.addCleanup(self.service.close)
        for name, value in dict(REST=1.5, ENDING=1.2, LOOKS=(0, 0.1), SILENCE=2, AGAIN=5).items():
            change = mock.patch.object(agent, name, value)
            change.start()
            self.addCleanup(change.stop)
        self.start(spent, lambda: (self.service.client(timeout=1), {"agent": "agent_1", "environment_id": "env_1"}), agent.Conversation)

    def test_two_questions(self):
        self.begin()
        first = self.ask()
        self.assertEqual(first[-1]["type"], "answer", first)
        self.assertEqual(self.ask(conversation=first[0]["id"])[-1]["type"], "answer")
        self.assertEqual((self.book().days, self.book().open, self.book().paused), ({self.today: 1500}, {}, []))
        self.assertEqual(self.service.asked.count("create"), 1)

    def test_what_costs_more_than_was_held(self):
        self.begin(cents=(40, 30))
        self.assertEqual(self.ask()[-1]["type"], "answer")   # it is paid for, so the reader gets it
        self.assertEqual(self.book().days, {self.today: 7050})
        self.assert_search_alone()
        self.assertEqual(self.service.asked.count("message"), 1)

    def test_a_new_session_of_which_nobody_knows(self):
        self.begin(faults={"create": ["lost"]})
        self.ask()
        self.assertEqual([n for _, n in self.book().open.values()], [agent.HOLD])
        self.assertIn("nobody knows", self.gate.closed())
        self.assert_search_alone()
        self.assertEqual(self.service.asked, ["create"])

    def test_what_anthropic_refuses(self):
        self.begin(refuse=400)
        self.assertIn(public.RESTING, self.ask()[-1]["text"])
        self.assertEqual((self.book().open, self.book().spent(self.today), self.gate.closed()), ({}, 0, ""))


# The public server as a program of its own, with a conversation that waits until it is told to go on.
PROGRAM = """
import sys, time
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import agent, server
go = Path(sys.argv[2])
class Talk:
    def __init__(self, client, ids, library, host=""):
        self.bill = agent.NOTHING
    def ask(self, question):
        self.bill = agent.UNKNOWN
        yield {"type": "step", "text": "Searching"}
        while not go.exists():
            time.sleep(0.02)
        self.bill = agent.Bill(1200, True)
        yield {"type": "answer", "parts": [{"text": "yes"}], "cited": [], "lost": [], "gap": False, "dollars": 0.12}
if len(sys.argv) > 3 and sys.argv[3] == "talk":
    agent.Conversation, agent.connect = Talk, None
    server.Pilot.__init__.__defaults__ = tuple((lambda: (None, {"agent": "a"})) if d is REAL else d for d in server.Pilot.__init__.__defaults__)
    server.public.forget_conversations = lambda *_: 0
server.main(sys.argv[4:])
""".replace("import agent, server\n", "import agent\nREAL = agent.connect\nimport server\n")


class ProgramTest(unittest.TestCase):
    """The server as systemd runs it: started, stopped and killed."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        search = self.folder / "site" / "search"
        search.mkdir(parents=True)
        for name, what in (("index-v2.json", {**base.INDEX, "text": {"file": "text-x.json", "id": "x"}}), ("text-x.json", base.TEXT),
                           ("sources.json", base.SOURCES)):
            (search / name).write_text(json.dumps(what), encoding="utf-8")
        (search / "search.js").write_text("// the search", encoding="utf-8")
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            self.port = s.getsockname()[1]

    def start(self, talk="talk", **environment):
        clean = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC", "LOGIBOT", "CREDENTIALS"))}
        p = subprocess.Popen([sys.executable, "-B", "-c", PROGRAM, str(TOOLS), str(self.folder / "go"), talk,
                              "--public", f"http://localhost:{self.port}", "--port", str(self.port),
                              "--search", str(self.folder / "site"), "--data", str(self.folder / "data")],
                             env={**clean, "LOGIBOT_LOCK": str(self.folder / "none.json"), "PYTHONIOENCODING": "utf-8", **environment},
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.addCleanup(lambda: (p.kill(), p.wait(), p.stdout.close()))
        end = time.monotonic() + 90   # importing the client can take long
        while time.monotonic() < end and p.poll() is None:
            with contextlib.suppress(OSError):
                self.status = json.loads(self.request("GET", "/logibot/status").read())
                return p
            time.sleep(0.05)
        self.fail(f"the server has not started: {p.poll()}")

    def request(self, method, path, body=None):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=20)
        self.addCleanup(c.close)
        c.request(method, path, None if body is None else json.dumps(body),
                  {"Content-Type": "application/json", "Host": f"localhost:{self.port}", "Origin": f"http://localhost:{self.port}"})
        return c.getresponse()

    def book(self):
        return ledger.Ledger(self.folder / "data").read()

    def assert_search(self):
        self.assertEqual(self.request("GET", "/search/search.js").read(), b"// the search")
        self.assertEqual(self.request("GET", "/logibot/").status, 200)

    def test_without_a_key_an_agent_or_the_switch(self):
        for environment, why in (({}, "switched off"), ({"LOGIBOT_ENABLE_PAID": "0"}, "switched off"),
                                 ({"LOGIBOT_ENABLE_PAID": "1"}, "not set up")):
            with self.subTest(environment=environment):
                p = self.start("real", **environment)
                self.assertFalse(self.status["ready"])
                self.assert_search()
                self.assertIn(public.RESTING, self.request("POST", "/logibot/ask", {"question": "q"}).read().decode("utf-8"))
                p.kill()
                self.assertIn(why, p.communicate()[0].decode("utf-8"))
                self.assertEqual((self.book().open, self.book().paused), ({}, []))

    @unittest.skipIf(os.name == "nt", "Windows has no SIGTERM")
    def test_a_stop_waits_for_the_questions_under_way(self):
        p = self.start(LOGIBOT_ENABLE_PAID="1")
        self.assertTrue(self.status["ready"])
        under_way = self.request("POST", "/logibot/ask", {"question": "q"})
        self.assertIn(b"conversation", under_way.readline())
        p.send_signal(signal.SIGTERM)
        end = time.monotonic() + 10
        while (late := self.request("POST", "/logibot/ask", {"question": "late"}).read()) and b"started again" not in late:
            self.assertLess(time.monotonic(), end, late)
        self.assert_search()
        self.assertIsNone(p.poll())
        (self.folder / "go").touch()
        self.assertIn(b'"answer"', under_way.read())
        self.assertEqual(p.wait(10), 0)
        self.assertEqual((self.book().open, self.book().paused, sum(self.book().days.values())), ({}, [], 1200))
        self.start(LOGIBOT_ENABLE_PAID="1")   # as every night
        self.assertTrue(self.status["ready"])

    def test_a_server_that_is_killed_pauses_at_the_next_start(self):
        p = self.start(LOGIBOT_ENABLE_PAID="1")
        self.assertIn(b"conversation", self.request("POST", "/logibot/ask", {"question": "q"}).readline())
        p.kill(), p.wait()
        for _ in range(2):
            p = self.start(LOGIBOT_ENABLE_PAID="1")
            self.assertFalse(self.status["ready"])
            self.assert_search()
            p.kill()
            self.assertIn("without a cost", p.communicate()[0].decode("utf-8"))
        self.assertEqual([n for _, n in self.book().open.values()], [agent.HOLD])


if __name__ == "__main__":
    unittest.main()
