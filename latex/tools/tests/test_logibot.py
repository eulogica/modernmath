"""Tests of tools/logibot: what LogiBot can look up, that it links only to what it has looked
up, that the pilot answers only its own page, that the public server keeps its limits and
forgets what it says it forgets, and that a conversation survives a broken connection.

They use a library of a few statements, and no test calls Claude: the conversations run
against a stand-in for the service on this computer, with the real client. Those are left out
where the Python package anthropic is not installed. The money has tests of its own, in
test_logibot_money.py and test_logibot_bill.py.

  python3 -m unittest discover -s latex/tools/tests -p 'test_logibot.py'
"""
import contextlib
import gzip
import http.client
import importlib.util
import io
import json
import re
import socket
import sys
import tempfile
import threading
import time
import unittest
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools" / "logibot"))

import agent  # noqa: E402
import ledger  # noqa: E402
import library as lib  # noqa: E402
import public  # noqa: E402
import server  # noqa: E402

HAS_CLIENT = importlib.util.find_spec("anthropic") is not None

ROWS = [   # label, kind, number, title, tag, page, flag, main result; text; proof
    (["def:derangement", "definition", "05A05.1.1", "Derangement", "0001", 1, "c", 0],
     "A derangement of a set X is a permutation of X without fixed points.", ""),
    (["thm:derangement-limit", "theorem", "05A05.1.7", "Limit of the proportion of derangements", "0002", 1, "p", 1],
     "The proportion of the derangements among all permutations of 1, …, n converges to 1/e.",
     "By inclusion and exclusion."),
    (["thm:hall-selection", "theorem", "05D15.1.5", "Hall’s marriage theorem", "0003", 2, "o", 1],
     "A family of finite sets has distinct representatives if and only if every k of them have at least k "
     "elements in their union.", "By compactness."),
]
INDEX = dict(
    commit="abc1234",
    areas=[["combinatorics", "Combinatorics", "05-XX", "combinatorics/", "sec-about"]],
    entries=[["05/00-about", "05", "Combinatorics", 0, "", "", "combinatorics/", "", 1, "", ""],
             ["05/01-derangements", "05A05.1", "Derangements", 0, "05A05", "", "combinatorics/derangements/",
              "sec-derangements", 0, "05A05+derangements", "000A"],
             ["05/02-hall", "05D15.1", "Hall’s marriage theorem", 0, "05D15", "", "combinatorics/hall/", "sec-hall", 0,
              "05D15+hall", ""]],
    statements=[r[0] for r in ROWS], classes=[])
TEXT = dict(id="x", labels=[r[0][0] for r in ROWS], statements=[r[1] for r in ROWS],
            proofs=[[i, r[2]] for i, r in enumerate(ROWS) if r[2]])
SOURCES = dict(id="x", uses={"thm:derangement-limit": ["def:derangement"]},
               statements=[r[1].replace("1/e", r"$\frac1e$") for r in ROWS], proofs=[[r[0][0], r[2]] for r in ROWS if r[2]],
               pages={"05/01-derangements": "How often does nobody get their own hat back?", "05/02-hall": ""})


def small():
    return lib.Library(INDEX, TEXT, SOURCES)


class LibraryTest(unittest.TestCase):
    def setUp(self):
        self.library = small()

    def test_not_every_word_has_to_be_found(self):
        text, labels = self.library.search("probability that a random permutation has no fixed point")
        self.assertEqual(labels[0], "def:derangement")
        self.assertIn("[[def:derangement]] Definition 05A05.1.1 (Derangement)", text)

    def test_what_comes_high_for_several_wordings_comes_first(self):
        _, labels = self.library.search(["marriage theorem", "distinct representatives", "permutation"])
        self.assertEqual(labels[0], "thm:hall-selection")

    def test_every_name_of_a_result_finds_it(self):
        for name in ("thm:hall-selection", "0003", "05D15.1.5", "Theorem 05D15.1.5", "[[THM:Hall-Selection]]"):
            self.assertEqual(self.library.find(name), ("s", 2), name)
        for name in ("05A05.1", "page 05A05.1", "sec-derangements", "000A"):
            self.assertEqual(self.library.find(name), ("e", 1), name)
        self.assertEqual(self.library.find("05-XX"), ("a", 0))
        self.assertIsNone(self.library.find("thm:riemann-hypothesis"))

    def test_kinds_and_areas_restrict_a_search(self):
        self.assertEqual(self.library.search("derangements", kinds=["definition"])[1], ["def:derangement"])
        self.assertEqual(self.library.search("derangements", kinds=["page"])[1], ["05A05.1"])
        self.assertIn("no area", self.library.search("derangements", area="99-XX")[0])

    def test_reading_shows_what_a_result_rests_on(self):
        text, labels = self.library.read("thm:derangement-limit", proofs=True)
        self.assertIn(r"converges to $\frac1e$", text)   # in LaTeX, not the text of the search
        self.assertIn("Proof. By inclusion and exclusion.", text)
        self.assertEqual(labels, ["thm:derangement-limit", "def:derangement"])
        self.assertIn("Used by: [[thm:derangement-limit]]", self.library.read("def:derangement")[0])
        self.assertEqual(self.library.read("05A05.1")[1], ["05A05.1", "def:derangement", "thm:derangement-limit"])
        self.assertIn("nobody get their own hat", self.library.read("05A05.1")[0])
        self.assertIn("nothing called", self.library.read("thm:nothing")[0])

    def test_the_introduction_of_a_page_helps_to_find_it(self):
        self.assertEqual(self.library.search("everyone gets the wrong hat")[1][0], "05A05.1")

    def test_a_search_names_the_words_that_modernmath_lacks(self):
        text, _ = self.library.search(["navier stokes", "random permutation"])
        self.assertTrue(text.startswith("Nowhere in ModernMath: navier, stokes, random."), text)
        self.assertNotIn("Nowhere", self.library.search("permutation without fixed points")[0])

    def test_files_of_different_builds_are_refused(self):
        with self.assertRaises(ValueError):
            lib.Library(INDEX, dict(TEXT, labels=TEXT["labels"][::-1]), SOURCES)
        with self.assertRaises(ValueError):
            lib.Library(INDEX, TEXT, dict(SOURCES, id="y"))


class SourceTest(unittest.TestCase):
    """What LogiBot reads is the LaTeX of the sources, so that no formula loses its form."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / "latex" / "tools"))

    def test_formulas_keep_their_form_and_references_become_numbers(self):
        names = {"thm:a": "05A15.1.2", "def:b": "05A15.1.1"}
        self.assertEqual(
            lib.as_written("\\label{thm:a}\\uses{def:b}\n\\origin{\\cite[p.~5]{X}}\nBy Definition~\\ref{def:b}, "
                           "$C_n=\\binom{2n}n$ for $n\\in\\{0,1\\}$; see \\eqref{eq:c}.", names),
            "By Definition~05A15.1.1, $C_n=\\binom{2n}n$ for $n\\in\\{0,1\\}$; see \\eqref{eq:c}.")

    def test_the_introduction_ends_before_the_list_of_statements(self):
        page = ("\\section{Catalan numbers}\\label{sec:c}\n\nThey count words of brackets.\n\n%s\n"
                "\\begin{itemize}\n\\item Definition.\n\\end{itemize}")
        for line in ("This page contains the following statements.", ""):
            self.assertEqual(lib.introduction(page % line).split("}")[-1].strip(), "They count words of brackets.")


class SettleTest(unittest.TestCase):
    def test_only_what_was_looked_up_becomes_a_link(self):
        parts, cited, lost = agent.settle(
            "Yes: this is [[thm:hall-selection]], not [[thm:derangement-limit]] or [[thm:invented]].",
            small(), {"thm:hall-selection"})
        self.assertEqual(cited, ["thm:hall-selection"])
        self.assertEqual(lost, ["thm:derangement-limit", "thm:invented"])
        self.assertEqual([p.get("cite") for p in parts if "cite" in p], ["thm:hall-selection"])
        self.assertEqual("".join(p.get("text", "") for p in parts), "Yes: this is , not or.")

    def test_drafts_show_no_marks(self):
        self.assertEqual(agent.Conversation._plain("Hall’s theorem [[thm:hall-selection]]. See [[thm:x"),
                         "Hall’s theorem. See")
        self.assertEqual(agent.Conversation._plain("On [0,1) it holds."), "On [0,1) it holds.")


class AgentFileTest(unittest.TestCase):
    def test_the_tools_of_the_agent_are_those_the_client_answers(self):
        import yaml
        _, head, prompt = (ROOT / "tools/logibot/agents/logibot/agent.md").read_text(encoding="utf-8").split("---\n", 2)
        config = yaml.safe_load(head)
        talk = agent.Conversation(None, {}, small())
        given = {"search_modernmath": {"queries": ["derangement"]}, "read_modernmath": {"names": ["0003"]}}
        self.assertEqual({t["name"] for t in config["tools"]}, set(given))
        for tool in config["tools"]:
            self.assertEqual(tool["input_schema"]["required"], list(given[tool["name"]]))
            text, failed = talk.look_up(tool["name"], given[tool["name"]])
            self.assertFalse(failed, text)
        self.assertEqual(talk.look_up("search_modernmath", {})[1], True)
        self.assertEqual(talk.look_up("other", {})[1], True)
        self.assertIn("[[05D15.1]]", prompt)

    def test_the_ids_are_found_from_either_folder(self):
        """"ant apply" names the files from the folder of the lock file, which is online/ for the server."""
        with tempfile.TemporaryDirectory() as folder:
            lock = Path(folder, "claude-lock.json")
            for up in (".", ".."):
                lock.write_text(json.dumps({"resources": {
                    f"{up}/agents/logibot/agent.md": {"kind": "agent", "id": "agent_1"},
                    f"{up}/agents/logibot/environment.yaml": {"kind": "environment", "id": "env_1"}}}), encoding="utf-8")
                self.assertEqual(agent.made(lock), {"agent": "agent_1", "environment_id": "env_1"})
            lock.write_text('{"resources": {}}', encoding="utf-8")
            self.assertRaises(ValueError, agent.made, lock)


class Talk:
    """A conversation that costs a quarter of a dollar and answers at once."""

    def __init__(self, client, ids, library, host=""):
        self.dollars = 0.0

    def ask(self, question):
        self.bill = agent.NOTHING
        if question == "offline":
            yield {"type": "error", "ours": True, "text": "No connection."}
            return
        self.bill = agent.Bill(2500, True)
        self.dollars += 0.25
        yield {"type": "step", "text": "Searching"}
        if question == "break":
            raise RuntimeError("a fault")
        yield {"type": "answer", "parts": [{"text": question}], "cited": [], "lost": [], "dollars": self.dollars}


class ServerTest(unittest.TestCase):
    def start(self, connect=lambda: (None, {}), limit=5.0, **more):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.site = Path(folder.name)
        (self.site / "search").mkdir()
        (self.site / "search" / "search.js").write_text("// the search", encoding="utf-8")
        (self.site / "secret.json").write_text("{}", encoding="utf-8")
        real, agent.Conversation = agent.Conversation, Talk
        self.addCleanup(setattr, agent, "Conversation", real)
        httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.handler(server.Pilot(small(), limit, self.site, connect, **more)))
        self.port = httpd.server_address[1]
        threading.Thread(target=httpd.serve_forever, args=(0.05,), daemon=True).start()
        self.addCleanup(httpd.server_close)
        self.addCleanup(httpd.shutdown)

    def request(self, method, path, body=None, **headers):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        self.addCleanup(c.close)
        c.request(method, path, None if body is None else json.dumps(body),
                  {"Content-Type": "application/json", **{k.replace("_", "-"): v for k, v in headers.items()}})
        r = c.getresponse()
        return r.status, r.read().decode("utf-8"), r.getheader("Location")

    def ask(self, question, conversation=None):
        body = self.request("POST", "/logibot/ask", {"question": question, "conversation": conversation})[1]
        return [json.loads(line) for line in body.splitlines()]

    def test_other_pages_cannot_ask(self):
        self.start()
        asked = {"question": "q"}
        self.assertEqual(self.request("POST", "/logibot/ask", asked, Origin="https://elsewhere.example")[0], 403)
        self.assertEqual(self.request("POST", "/logibot/ask", asked, Host="elsewhere.example")[0], 403)
        self.assertEqual(self.request("POST", "/logibot/ask", asked, Content_Type="text/plain")[0], 403)
        self.assertEqual(self.request("GET", "/logibot/status", Host="elsewhere.example")[0], 403)
        self.assertFalse((self.site / "questions.jsonl").exists())

    def test_a_refusal_arrives_when_the_question_comes_late(self):
        self.start()
        for kind, size in (("text/plain", 16), ("application/json", 100_000)):
            c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
            self.addCleanup(c.close)
            c.putrequest("POST", "/logibot/ask")
            c.putheader("Content-Type", kind)
            c.putheader("Content-Length", str(size))
            c.endheaders()
            time.sleep(0.1)   # an answer that does not wait for the question is sent now, and lost
            c.send(b"x" * size)
            time.sleep(0.1)
            self.assertIn(c.getresponse().status, (400, 403))

    def test_files_and_addresses(self):
        self.start()
        self.assertEqual(self.request("GET", "/search/search.js")[1], "// the search")
        for path in ("/search/../secret.json", "/search/..%2fsecret.json", "/search/nothing.js"):
            self.assertEqual(self.request("GET", path)[0], 404, path)
        self.assertEqual(self.request("GET", "/combinatorics/hall/")[2], "https://modernmath.com/combinatorics/hall/")
        self.assertEqual(self.request("GET", "//elsewhere.example/")[2], "https://modernmath.com/elsewhere.example/")

    def test_a_question_is_answered_and_recorded(self):
        self.start()
        events = self.ask("When do sets have distinct representatives?")
        self.assertEqual([e["type"] for e in events], ["conversation", "step", "answer"])
        row = json.loads((self.site / "questions.jsonl").read_text(encoding="utf-8"))
        self.assertEqual((row["question"], row["steps"], row["dollars"]),
                         ("When do sets have distinct representatives?", ["Searching"], 0.25))
        again = self.ask("And infinite sets?", events[0]["id"])
        self.assertEqual((again[0]["id"], again[-1]["dollars"]), (events[0]["id"], 0.5))
        for bad in ("", "x" * 1001, 5):
            self.assertEqual(self.request("POST", "/logibot/ask", {"question": bad})[0], 400)

    def test_a_fault_is_said_and_recorded(self):
        self.start()
        with contextlib.redirect_stderr(io.StringIO()) as window:
            events = self.ask("break")
        self.assertIn("went wrong", events[-1]["text"])
        self.assertIn("a fault", window.getvalue())
        self.assertIn("went wrong", json.loads((self.site / "questions.jsonl").read_text(encoding="utf-8"))["error"])
        self.assertEqual(self.ask("q", events[0]["id"])[-1]["type"], "answer")

    def test_the_run_stops_at_its_limit(self):
        self.start(limit=0.5)
        self.assertEqual([self.ask("q")[-1]["type"] for _ in range(3)], ["answer", "answer", "error"])

    def test_without_a_sign_in_the_page_says_so(self):
        def connect():
            raise agent.NotReady("Not set up.")
        self.start(connect)
        self.assertEqual(json.loads(self.request("GET", "/logibot/status")[1])["why"], "Not set up.")
        self.assertEqual(self.ask("q"), [{"type": "error", "text": "Not set up."}])


class Service:
    """A stand-in for the Claude service on this computer. Its agent looks at Hall's theorem and
    answers. It says what a session has cost before each pause, and in the session itself.

    cents: what each request to the model costs; breaks: the first stream closes right after the
    call, before its result; refuse: the status with which everything is refused; faults: what goes
    wrong, once each, by the kind of request, such as {"message": ["lost"]}:
      a number   it is refused with this status, and nothing is done;
      "lost"     it is done, and the connection closes without a reply;
      "gone"     nothing is done, and the connection closes without a reply;
      "slow"     it is done, and the reply comes too late;
    ends: how the answers end: "end_turn", another reason to stop, "terminated", "late", after a second,
    or "never", until it is stopped, or "deaf", not even then; what the last two cost is not said;
    pings: a stream goes on for ten seconds without events, and has signs of life in it; usage: changes what is said about the
    cost, given the usage and whether it comes as an event."""

    def __init__(self, answer="This is Hall’s theorem [[thm:hall-selection]].", breaks=False, refuse=None, cents=(3, 4),
                 faults=None, ends="end_turn", usage=lambda usage, event: usage, pings=False):
        self.pings = pings
        self.answer, self.breaks, self.refuse, self.cents = answer, breaks, refuse, cents
        self.faults, self.ends, self.usage = {k: list(v) for k, v in (faults or {}).items()}, ends, usage
        self.sessions, self.sent, self.asked, self.streams, self.new = {}, [], [], 0, threading.Condition()
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def give(self, body, status=200):
                body = json.dumps(body).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def handle_one(self, kind, do):
                """Does what is asked, and gives the reply, unless something is to go wrong."""
                outer.asked.append(kind)
                fault = outer.refuse or (outer.faults.get(kind) or [None]).pop(0)
                if isinstance(fault, int):
                    return self.give({"type": "error", "error": {"type": "an_error", "message": "no"}}, fault)
                found = None if fault == "gone" else do()
                if fault == "slow":
                    time.sleep(1.5)
                if fault:
                    self.close_connection = True
                    return self.connection.shutdown(socket.SHUT_RDWR)
                if found is not None:
                    self.give(found)

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                parts = self.path.split("?")[0].split("/")
                if parts[-1] != "events":
                    return self.handle_one("create", lambda: outer.create(body))
                [event] = body["events"]
                kind = {"user.message": "message", "user.custom_tool_result": "result", "user.interrupt": "interrupt"}[event["type"]]
                self.handle_one(kind, lambda: outer.act(outer.sessions[parts[-2]], event))

            def do_GET(self):
                parts = self.path.split("?")[0].split("/")
                if parts[-1] == "stream":
                    self.handle_one("stream", lambda: outer.stream(self, outer.sessions[parts[-3]]))
                elif parts[-1] == "events":
                    self.handle_one("history", lambda: {"data": outer.sessions[parts[-2]].events, "next_page": None})
                else:
                    self.handle_one("session", lambda: outer.session(outer.sessions[parts[-1]]))
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.httpd.serve_forever, args=(0.05,), daemon=True).start()

    one = None   # making a client takes a second, so all tests share the connections of one

    def client(self, **how):
        """The real client, which takes this for Anthropic."""
        import anthropic
        Service.one = Service.one or anthropic.Anthropic(api_key="test")
        return Service.one.with_options(base_url=f"http://127.0.0.1:{self.httpd.server_address[1]}", **how)

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()

    def create(self, body):
        self.created = body
        one = SimpleNamespace(id=f"sesn_{len(self.sessions) + 1}", events=[], cents=0, tokens=0, status="idle")
        self.sessions[one.id] = one
        return self.session(one)

    def session(self, one):
        return {"id": one.id, "type": "session", "status": one.status, "usage": self.usage(self.spent(one), False)}

    @staticmethod
    def spent(one):
        return {"list_cost": {"amount": str(one.cents), "currency": "USD"}, "output_tokens": one.tokens}

    def add(self, one, *events):
        with self.new:
            for e in events:
                one.events.append({"id": f"{one.id}_{len(one.events)}", "processed_at": "2026-12-26T10:00:00Z", **e})
            self.new.notify_all()

    def model(self, one, cents, *events, over=True):
        """One request to the model, which gives these events and costs so much."""
        self.add(one, {"type": "span.model_request_start"}, *events)
        if over:
            one.cents, one.tokens = one.cents + cents, one.tokens + 50
            self.add(one, {"type": "span.model_request_end", "is_error": False, "model_request_start_id": "x", "model_usage": {
                "input_tokens": 900, "output_tokens": 50, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0}})

    def pause(self, one, why, **more):
        one.status = "idle"
        usage = self.usage(self.spent(one), True)
        self.add(one, *([{"type": "session.usage", "usage": usage}] if usage else []),
                 {"type": "session.status_idle", "stop_reason": {"type": why, **more}})

    def act(self, one, event):
        self.sent.append(event)
        reply = {"data": [event]}
        if event["type"] == "user.interrupt" and self.ends == "deaf":   # it waits in vain
            self.add(one, {**event, "processed_at": None})
            return reply
        self.add(one, event)
        if event["type"] == "user.interrupt":
            if one.status == "running":
                self.pause(one, "end_turn")
            return reply
        one.status = "running"
        if event["type"] == "user.message":
            self.add(one, {"type": "session.status_running"})
            self.model(one, self.cents[0], {"type": "agent.message", "content": [{"type": "text", "text": "Let me look."}]},
                       {"type": "agent.custom_tool_use", "name": "read_modernmath", "input": {"names": ["0003"]},
                        "evaluated_permission": "allow"})
            self.pause(one, "requires_action", event_ids=[one.events[-2]["id"]])
        elif event["custom_tool_use_id"] not in one.__dict__.setdefault("done", []):   # a second result has no effect
            one.done.append(event["custom_tool_use_id"])
            self.model(one, self.cents[1], {"type": "agent.message", "content": [{"type": "text", "text": self.answer}]},
                       over=self.ends not in ("never", "deaf"))
            if self.ends == "terminated":
                one.status = "terminated"
                self.add(one, {"type": "session.status_terminated"})
            elif self.ends == "late":
                threading.Timer(1, self.pause, (one, "end_turn")).start()
            elif self.ends not in ("never", "deaf"):
                self.pause(one, self.ends)
        return reply

    def stream(self, h, one):
        with self.new:
            at, first, end = len(one.events), self.streams == 0, time.monotonic() + 10 * self.pings
            self.streams += 1
        h.send_response(200)
        h.send_header("Content-Type", "text/event-stream")
        h.end_headers()
        h.wfile.flush()
        h.close_connection = True
        try:
            while True:
                with self.new:
                    self.new.wait_for(lambda: len(one.events) > at, timeout=0.1 if self.pings else 1)
                    fresh = one.events[at:]
                    at = len(one.events)
                for e in fresh:
                    if self.breaks and first and e["type"] == "agent.custom_tool_use":
                        return   # the call is lost, and has to be found in the history
                    if e["type"] == "agent.message":
                        piece = {"type": "event_delta", "event_id": e["id"], "delta": {
                            "type": "content_delta", "index": 0, "content": {"type": "text", "text": e["content"][0]["text"][:12]}}}
                        h.wfile.write(f"event: event_delta\ndata: {json.dumps(piece)}\n\n".encode())
                    h.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())
                if self.pings:
                    h.wfile.write(b'event: ping\ndata: {"type": "ping"}\n\n')
                h.wfile.flush()
                if not fresh and time.monotonic() > end:
                    return
        except ConnectionError:
            pass


class Clock:
    def __init__(self, *when):
        self.time = datetime(*when, tzinfo=timezone.utc)

    def __call__(self):
        return self.time

    def on(self, **much):
        self.time += timedelta(**much)


class GateTest(unittest.TestCase):
    def gate(self, **how):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder, self.clock = Path(folder.name), Clock(2026, 12, 30, 12)
        return public.Gate(self.folder, clock=self.clock, paid=True, **how)

    def ask(self, gate, address="192.0.2.1", dollars="0.05"):
        ticket, why = gate.enter(address)
        if ticket:
            gate.leave(ticket, agent.Bill(ledger.units(dollars), True))
        self.clock.on(seconds=20)
        return why

    def test_one_place_has_so_many_questions_a_day(self):
        gate = self.gate(per_address=3)
        self.assertEqual([self.ask(gate)[:7] for _ in range(4)], ["", "", "", "LogiBot"])
        self.assertEqual(self.ask(gate, "192.0.2.2"), "")
        self.clock.on(days=1)
        self.assertEqual(self.ask(gate), "")

    def test_a_connection_with_many_addresses_is_one_place(self):
        self.assertEqual(public.network("2001:db8:1:2::1"), public.network("2001:db8:1:2:ffff::9"))
        self.assertNotEqual(public.network("2001:db8:1:2::1"), public.network("2001:db8:1:3::1"))
        self.assertEqual(public.network("::ffff:192.0.2.1"), "192.0.2.1")
        self.assertEqual(public.network("nonsense"), "unknown")

    def test_not_too_many_in_a_minute_or_at_once(self):
        gate = self.gate()
        for _ in range(public.PER_MINUTE):
            gate.leave(gate.enter("192.0.2.1")[0], agent.Bill(100, True))
        self.assertIn("minute", gate.enter("192.0.2.1")[1])
        self.clock.on(minutes=1)
        tickets = [gate.enter(f"192.0.2.{n}")[0] for n in range(public.AT_ONCE)]
        self.assertTrue(all(tickets))
        self.assertIn("busy", gate.enter("192.0.2.99")[1])
        gate.leave(tickets[0], agent.Bill(100, True))
        self.assertEqual(gate.enter("192.0.2.99")[1], "")

    def test_the_dollars_of_a_day_and_a_month_survive_a_new_start(self):
        gate = self.gate(per_day=1, per_month="1.5")
        self.assertEqual([self.ask(gate, dollars="0.5") for _ in range(2)], ["", ""])
        gate = public.Gate(self.folder, per_day=1, per_month="1.5", clock=self.clock, paid=True)
        self.assertIn("today", self.ask(gate))
        self.clock.on(days=1)
        self.assertEqual(self.ask(gate, dollars="0.5"), "")
        self.assertIn("this month", self.ask(gate))
        self.clock.on(days=1)   # January
        self.assertEqual(self.ask(gate), "")

    def test_questions_under_way_count_too(self):
        gate = self.gate(per_day=1)   # two conversations at the most
        self.assertEqual([bool(gate.enter(f"192.0.2.{n}")[0]) for n in range(3)], [True, True, False])

    def test_what_is_written_down(self):
        gate = self.gate()
        self.ask(gate, "192.0.2.77")
        gate.record(dict(at="2026-12-30T12:00:07+00:00", question="q"))
        written = "".join(f.read_text(encoding="utf-8") for f in self.folder.rglob("*") if f.is_file())
        self.assertNotIn("192.0.2", written)
        self.assertNotIn("12:00", written)
        self.assertEqual(json.loads((self.folder / "questions" / "2026-12-30.jsonl").read_text(encoding="utf-8")), {"at": "2026-12-30", "question": "q"})
        self.clock.on(days=public.RECORDS)
        gate.forget()
        self.assertTrue(list((self.folder / "questions").iterdir()))
        self.clock.on(days=1)
        gate.forget()
        self.assertFalse(list((self.folder / "questions").iterdir()))

    def test_old_conversations_are_deleted_at_anthropic(self):
        asked, deleted, stopped = {}, [], []

        def session(name, host="ask.example.org", status="idle"):
            return SimpleNamespace(id=name, status=status, metadata={"host": host} if host else None)

        def delete(name):
            if name == "stubborn":
                raise RuntimeError("no")
            deleted.append(name)
        found = [session("a"), session("pilot", host=None), session("stubborn"), session("busy", status="running"),
                 session("other", host="elsewhere.example"), session("b", status="terminated")]
        sessions = SimpleNamespace(list=lambda **how: asked.update(how) or iter(found), delete=delete,
                                   events=SimpleNamespace(send=lambda name, events: stopped.append((name, events[0]["type"]))))
        client = SimpleNamespace(beta=SimpleNamespace(sessions=sessions))
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(public.forget_conversations(client, "agent_1", "ask.example.org"), 2)
        self.assertEqual((deleted, stopped, asked["agent_id"]), (["a", "b"], [("busy", "user.interrupt")], "agent_1"))
        age = datetime.now(timezone.utc) - asked["created_at_lt"]
        self.assertAlmostEqual(age.total_seconds(), public.HOURS * 3600, delta=60)


class PublicServerTest(ServerTest):
    """The public server. The tests of the pilot hold for it too, but for those written anew here."""
    ORIGIN = "https://ask.example.org"

    def start(self, **more):
        super().start(origin=self.ORIGIN, gate=public.Gate(self.folder(), **{"paid": True, **more.pop("limits", {})}), **more)

    def spent(self):
        return sum(ledger.Ledger(self.data).read().days.values()) / ledger.DOLLAR

    def folder(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.data = Path(folder.name)
        return self.data

    def request(self, method, path, body=None, **headers):
        own = {"Host": "ask.example.org", "X_Forwarded_For": "192.0.2.1", **({"Origin": self.ORIGIN} if method == "POST" else {})}
        return super().request(method, path, body, **{**own, **headers})

    def test_other_pages_cannot_ask(self):
        self.start()
        asked = {"question": "q"}
        for wrong in ({"Origin": "https://elsewhere.example"}, {"Origin": "null"}, {"Host": "elsewhere.example"},
                      {"Host": f"127.0.0.1:{self.port}"}, {"Content_Type": "text/plain"}):
            self.assertEqual(self.request("POST", "/logibot/ask", asked, **wrong)[0], 403, wrong)
        self.assertFalse(list(self.data.rglob("*.jsonl")))

    def test_a_question_is_answered_and_recorded(self):
        self.start()
        self.assertEqual([e["type"] for e in self.ask("Who?")], ["conversation", "step", "answer"])
        row = json.loads(next(self.data.rglob("*.jsonl")).read_text(encoding="utf-8"))
        self.assertEqual((row["question"], len(row["at"])), ("Who?", 10))
        self.assertFalse((self.site / "questions.jsonl").exists())
        self.assertEqual(self.ask("q", ["not", "a", "name"])[-1]["type"], "answer")

    def test_a_fault_is_said_and_recorded(self):
        self.start()
        with contextlib.redirect_stderr(io.StringIO()) as window:
            events = self.ask("break")
        self.assertIn("cannot answer at the moment", events[-1]["text"])
        self.assertNotIn("window", events[-1]["text"])
        self.assertIn("a fault", window.getvalue())
        self.assertEqual(self.spent(), 0.25)

    def test_the_run_stops_at_its_limit(self):
        self.start(limits=dict(per_day="0.9"))   # 0.25, then 0.25 more, and then 0.5 is too much
        self.assertEqual([self.ask("q")[-1]["type"] for _ in range(3)], ["answer", "answer", "error"])

    def test_a_question_that_did_not_reach_anthropic_costs_nothing(self):
        self.start()
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertIn("cannot answer at the moment", self.ask("offline")[-1]["text"])
        self.assertEqual(self.spent(), 0)
        self.assertEqual(self.ask("q")[-1]["type"], "answer")

    def test_a_reader_cannot_pass_for_another(self):
        self.start(limits=dict(per_address=1, per_day=100))
        self.assertEqual(self.ask("q")[-1]["type"], "answer")
        body = self.request("POST", "/logibot/ask", {"question": "q"}, X_Forwarded_For="198.51.100.9, 192.0.2.1")[1]
        self.assertIn("your network", body)

    def test_without_a_sign_in_the_page_says_so(self):
        def connect():
            raise agent.NotReady("The secret plans.")
        self.start(connect=connect)
        self.assertNotIn("secret", self.request("GET", "/logibot/status")[1])
        self.assertNotIn("secret", str(self.ask("q")))
        self.assertEqual(self.ask("q")[-1]["type"], "error")

    def test_a_conversation_that_will_be_deleted_is_not_gone_on_with(self):
        self.start()
        pilot = server.Pilot(small(), 0, self.site, lambda: (None, {}), public.Gate(self.folder(), paid=True), self.ORIGIN)
        name = pilot.conversation(None)[0]
        self.assertEqual(pilot.conversation(name)[0], name)
        talk, busy, began = pilot.conversations[name]
        pilot.conversations[name] = talk, busy, began - timedelta(hours=public.HOURS - 1)
        self.assertNotEqual(pilot.conversation(name)[0], name)

    def test_the_privacy_notice_has_the_numbers_of_the_server(self):
        self.start()
        page = self.request("GET", "/logibot/privacy")[1]
        self.assertIn(f"deleted after {public.RECORDS} days", page)
        self.assertIn(f"about {public.HOURS} hours after it began", page)

    def test_how_files_are_sent(self):
        self.start()
        (self.site / "search" / "sources.json").write_text("{}", encoding="utf-8")

        def get(path, **headers):
            c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
            self.addCleanup(c.close)
            c.request("GET", path, headers={"Host": "ask.example.org", **{k.replace("_", "-"): v for k, v in headers.items()}})
            r = c.getresponse()
            return r, r.read()
        r, body = get("/logibot/", Accept_Encoding="gzip")
        self.assertEqual(r.getheader("Content-Encoding"), "gzip")
        self.assertIn(b"LogiBot", gzip.decompress(body))
        self.assertNotIn("unsafe-inline'; img", r.getheader("Content-Security-Policy").split("style-src")[0])
        again, body = get("/logibot/", If_None_Match=r.getheader("ETag"))
        self.assertEqual((again.status, body), (304, b""))
        self.assertEqual(get("/search/sources.json")[0].status, 404)


class OnlineTest(unittest.TestCase):
    """The files of the public server agree with each other, with the program and with their guide."""
    ONLINE = lib.HERE / "online"

    def options(self):
        unit = (self.ONLINE / "logibot.service").read_text(encoding="utf-8").replace("\\\n", " ")
        return dict(re.findall(r"--([a-z-]+) (\S+)", re.search(r"^ExecStart=(.*)$", unit, re.M).group(1)))

    def test_the_address_and_the_port(self):
        given, caddy = self.options(), (self.ONLINE / "Caddyfile").read_text(encoding="utf-8")
        address = given["public"].removeprefix("https://")
        self.assertRegex(caddy, rf"(?m)^{re.escape(address)} \{{$")
        self.assertIn(f"reverse_proxy 127.0.0.1:{given['port']}\n", caddy)
        self.assertIn(f"127.0.0.1:{given['port']}/logibot/status", (self.ONLINE / "install.sh").read_text(encoding="utf-8"))
        self.assertIn(f"https://{address}/logibot/", (self.ONLINE / "README.md").read_text(encoding="utf-8"))
        # The search page links to LogiBot only while it is online, and then to this address.
        page = (lib.HERE.parents[1] / "latex" / "tools" / "search.html").read_text(encoding="utf-8")
        self.assertLessEqual(set(re.findall(r'href="([^"]*/logibot[^"]*)"', page)), {f"https://{address}/logibot/"})

    def test_the_guide_has_the_right_limits(self):
        given = self.options()
        table = dict(re.findall(r"^\| (.*?) \| (.*?) \|", (self.ONLINE / "README.md").read_text(encoding="utf-8"), re.M))
        self.assertEqual([table[k] for k in (
            "Questions a day from one network address", "Spending a day, at list prices", "Spending a month, at list prices",
            "Questions a minute from one network address", "Questions at the same time", "Spending of one conversation",
            "Days that a question is kept on the server", "Hours until the server deletes a conversation at Anthropic")],
            [given["per-address"], "$" + given["per-day"], "$" + given["per-month"], str(public.PER_MINUTE), str(public.AT_ONCE),
             f"${agent.BUDGET / 100:.2f}", str(public.RECORDS), str(public.HOURS)])

    def test_the_key_has_the_name_that_the_program_looks_for(self):
        unit = (self.ONLINE / "logibot.service").read_text(encoding="utf-8")
        self.assertIn(f"LoadCredential={agent.KEY}:/etc/logibot/{agent.KEY}\n", unit)

    def test_nothing_is_spent_unless_a_person_says_so(self):
        """The unit that is installed gives the search alone; what switches LogiBot on is in the guide only."""
        unit, guide, install = ((self.ONLINE / name).read_text(encoding="utf-8") for name in ("logibot.service", "README.md", "install.sh"))
        self.assertEqual(re.findall(rf"{server.SWITCH}=(\S*)", unit), ["0"])
        self.assertIn(f"Environment={server.SWITCH}=1\\n' > /etc/systemd/system/logibot.service.d/paid.conf", guide)
        self.assertNotIn(server.SWITCH, install)
        self.assertNotIn("spent.json", install)

    def test_the_server_has_time_to_finish_its_questions(self):
        unit = (self.ONLINE / "logibot.service").read_text(encoding="utf-8")
        self.assertGreater(int(re.search(r"(?m)^TimeoutStopSec=(\d+)$", unit).group(1)), server.LAST)

    def test_the_limit_at_anthropic_is_not_above_that_of_the_month(self):
        guide = (self.ONLINE / "README.md").read_text(encoding="utf-8")
        [limit] = re.findall(r"monthly spend limit of \$(\d+)", guide)
        self.assertLessEqual(int(limit), int(self.options()["per-month"]))

    def test_a_folder_that_cannot_be_served_is_refused(self):
        with tempfile.TemporaryDirectory() as folder, self.assertRaises((OSError, SystemExit)):
            server.main(["--check", "--search", folder])


class PictureTest(unittest.TestCase):
    def test_every_pose_of_the_page_has_its_picture(self):
        for name in ("capybara", "searching", "found", "nothing", "face"):
            self.assertIn(name, (lib.HERE / "page.html").read_text(encoding="utf-8"))
            self.assertTrue((lib.HERE / "pictures" / f"{name}.webp").is_file(), name)


@unittest.skipUnless(HAS_CLIENT, "needs the Python package anthropic")
class ConversationTest(unittest.TestCase):
    def talk(self, **how):
        self.service = Service(**how)
        self.addCleanup(self.service.close)
        return agent.Conversation(self.service.client(), {"agent": "agent_1", "environment_id": "env_1"}, small())

    def test_a_lookup_and_an_answer(self):
        talk = self.talk()
        events = list(talk.ask("When do sets have distinct representatives?"))
        self.assertEqual(events[-1]["type"], "answer", events)
        self.assertEqual((events[-1]["cited"], events[-1]["lost"], events[-1]["dollars"]), (["thm:hall-selection"], [], 0.07))
        self.assertIn({"type": "step", "text": "Reading Theorem 05D15.1.5 (Hall’s marriage theorem)"}, events)
        self.assertEqual(self.service.created["budget"]["max_list_cost"], {"amount": str(agent.BUDGET), "currency": "USD"})
        result = self.service.sent[1]
        self.assertEqual((result["custom_tool_use_id"], result["is_error"]), ("sesn_1_4", False))
        self.assertIn("distinct representatives", result["content"][0]["text"])
        # A second question in the same session is not answered by the end of the first.
        self.service.answer = "It needs finite sets [[05D15.1]]."
        self.assertEqual(list(talk.ask("And infinite sets?"))[-1]["lost"], ["05D15.1"])

    def test_a_gap_is_reported_and_its_mark_taken_out(self):
        last = list(self.talk(answer="ModernMath lacks it. The nearest is [[thm:hall-selection]]. [[none]]").ask("q"))[-1]
        self.assertEqual((last["gap"], last["cited"], last["lost"]), (True, ["thm:hall-selection"], []))
        self.assertEqual(last["parts"][-1], {"text": "."})
        self.assertFalse(list(self.talk().ask("q"))[-1]["gap"])

    def test_a_broken_stream_loses_no_call_and_answers_it_once(self):
        events = list(self.talk(breaks=True).ask("q"))
        self.assertEqual(events[-1].get("cited"), ["thm:hall-selection"], events)
        self.assertEqual(self.service.streams, 2)
        self.assertEqual([e["type"] for e in self.service.sent], ["user.message", "user.custom_tool_result"])

    def test_a_refused_sign_in_is_said_in_words(self):
        talk = self.talk(refuse=401)
        events = list(talk.ask("q"))
        self.assertFalse(talk.reached)
        self.assertEqual([e["type"] for e in events], ["error"])
        self.assertIn("sign-in", events[0]["text"])

    def test_a_conversation_deleted_at_anthropic_gives_way_to_a_new_one(self):
        talk = self.talk()
        talk.host = "ask.example.org"
        self.assertEqual(list(talk.ask("q"))[-1]["type"], "answer")
        self.assertEqual(self.service.created["metadata"], {"host": "ask.example.org"})
        self.service.refuse = 404
        self.assertIn("has ended", list(talk.ask("q"))[-1]["text"])
        self.assertEqual((talk.session, talk.reached), (None, False))

    def test_a_reader_who_leaves_stops_the_session(self):
        talk = self.talk()
        events = talk.ask("q")
        next(events)
        events.close()
        self.assertIsNone(talk.session)
        self.assertEqual(self.service.sent[-1]["type"], "user.interrupt")
        self.assertEqual(talk.bill, agent.Bill(agent.HOLD, True))


if __name__ == "__main__":
    unittest.main()
