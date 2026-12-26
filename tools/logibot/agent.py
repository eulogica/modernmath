#!/usr/bin/env python3
"""A conversation with LogiBot: its lookups are run here, and its citations are checked.

LogiBot is a Claude Managed Agent, described by agents/logibot/agent.md and created from that
file with "ant apply" (README.md). Anthropic runs the agent; each conversation of a reader is
one session of it, with a spending limit of its own (BUDGET). The agent can do two things,
search and read ModernMath, and both are done here, by library.py.

ask() gives what happens while LogiBot answers, as dicts:

  {"type": "step", "text"}     it is looking something up
  {"type": "draft", "text"}    the answer so far, as it is written
  {"type": "answer", "parts", "cited", "lost", "gap", "dollars"}   the answer, checked
  {"type": "error", "text"}    there is no answer, and why, in words for the reader; with "ours"
                               if the fault lies with whoever runs LogiBot, not with the question

A citation, [[label]], becomes a link only if ModernMath has what it names and a lookup of
this conversation showed it (settle()). Anything else is taken out and counted in "lost".
"gap" says that ModernMath does not answer the question: LogiBot then ends with [[none]].

The lookups take milliseconds, so the sessions run without async tools: their documentation
advises that where all calls are short. ask() answers each call as its event comes, which
is what a session with async tools needs too.

When ask() is over, "bill" says what the question has cost, and whether that is sure. For this,

* what may cost money, a new session and a question, is sent once. The client would send it again
  after a lost reply, and Anthropic has no way to tell that it is the same. What can be repeated
  without harm is repeated: reading, the result of a lookup, and a request to stop;
* a question counts as sent unless Anthropic has refused it in so many words, or was not reached;
* only a reading that belongs to the end of the answer is believed (Meter);
* an answer that is given up is stopped, if it can be between two requests to the model, and is over
  only when the history of the session says so.

BUDGET is no hard limit: Anthropic looks at it between two requests to the model, so the request that
passes it is still finished, and paid for.
"""
import json
import os
import re
import time
from pathlib import Path
from typing import NamedTuple

from ledger import CENT

HERE = Path(__file__).resolve().parent
LOCK = Path(os.environ.get("LOGIBOT_LOCK") or HERE / "claude-lock.json")    # written by "ant apply", with the ids
KEY = "anthropic-key"               # on a server, the credential of its systemd unit with the API key
AGENT = "/agents/logibot/agent.md"  # the lock file names both from its own folder: ./agents/..., or ../agents/... in online/
ENVIRONMENT = "/agents/logibot/environment.yaml"
BUDGET = 50        # US cents, at list prices, for one conversation
HOLD = BUDGET * CENT   # the same in units of ledger.py: held for a question until its cost is known
PATIENCE = 180     # seconds for one answer
SILENCE = 45       # seconds without an event before the stream is opened again
REPLY = 60         # seconds for the reply to what is sent only once
AGAIN = 20         # seconds for the reply to what can be sent again
REST = 60          # seconds for an answer that is given up to come to its end, or to a lookup, by itself
ENDING = 20        # seconds for it to come to its end after it was stopped
LOOKS = (0, 1, 2)  # seconds before each look for a cost that did not come with the end of the answer
CITATION = re.compile(r"\[\[([^\[\]\n]{1,120})\]\]")
GAP = re.compile(r"\s*\[\[none\]\]")

SETUP = "LogiBot is not set up on this computer yet: see “Set LogiBot up” in tools/logibot/README.md."


class TooLong(Exception):
    """There was no answer in PATIENCE seconds."""


class NotReady(Exception):
    """LogiBot cannot answer on this computer yet; the text says what is missing."""


class Bill(NamedTuple):
    """What a question has cost, in units of ledger.py. If that is not sure, it is the least that has
    to be held for it, and why says what is not known, without a word about the question."""
    cost: int
    sure: bool
    why: str = ""


NOTHING = Bill(0, True)   # nothing was sent that costs anything
UNKNOWN = Bill(HOLD, False, "the program broke off")


def made(lock):
    """The ids of the agent and its environment, from the file that "ant apply" wrote."""
    ids = {name: one["id"] for name, one in json.loads(lock.read_text(encoding="utf-8"))["resources"].items()}
    [agent], [environment] = ([ids[n] for n in ids if n.endswith(end)] for end in (AGENT, ENVIRONMENT))
    return {"agent": agent, "environment_id": environment}


def connect():
    """(client, ids): the Claude client and the ids of the agent and its environment."""
    try:
        import anthropic
    except ImportError:
        raise NotReady(SETUP + " The Python package “anthropic” is missing.") from None
    try:
        ids = made(LOCK)
    except (OSError, ValueError, KeyError, TypeError):
        raise NotReady(SETUP + " The agent has not been created (claude-lock.json).") from None
    folder = os.environ.get("CREDENTIALS_DIRECTORY")
    key, own = Path(folder, KEY) if folder else None, {}
    if key and key.is_file():
        try:
            own = dict(api_key=key.read_text(encoding="utf-8").strip())
        except (OSError, ValueError):
            raise NotReady(SETUP + " The key cannot be read.") from None
    return anthropic.Anthropic(**own, max_retries=0, timeout=REPLY), ids


# ------------------------------------------------------------------ what an error means
def of_class(err, *names):
    """Whether an error is of a class with one of these names. Those of the connection come from the
    HTTP library of the client, which is not always the same."""
    return any(c.__name__ in names for c in type(err).__mro__)


def refused(err):
    """Whether an error shows that the request did nothing: Anthropic said no, or was never reached.
    Not so after a timeout, a broken connection, a conflict (409) or a fault of the service (5xx)."""
    import anthropic
    if isinstance(err, anthropic.APIStatusError):
        return err.status_code in (400, 401, 402, 403, 404, 413, 422, 429)
    if isinstance(err, anthropic.APIConnectionError):
        return of_class(err.__cause__, "ConnectError", "ConnectTimeout")
    return no_credentials(err)


def no_credentials(err):
    """How the client says that it has no credentials."""
    return isinstance(err, TypeError) and "authentication" in str(err)


def passing(err):
    """Whether reading again may help after this error."""
    import anthropic
    if isinstance(err, anthropic.APIStatusError):
        status = err.status_code or 500
        return not 400 <= status < 500 or status in (408, 409, 429)
    return isinstance(err, anthropic.APIError) or of_class(err, "TransportError")


class Meter:
    """What a session says that it has cost, question by question.

    Anthropic counts the cost of a session from its beginning, in whole cents and tokens, and says
    it in an event "session.usage" right before each pause of the session. A reading is believed if
    nothing has happened since, no reading was ever higher, and it has in it all that LogiBot has done:
    it is higher than the one before if LogiBot has worked in between, and has all tokens of the
    requests to the model that are over. It is that of the question if the answer has come to its end,
    and no request was broken off on the way. If not, the cost is not sure, and "doubt" says why."""

    def __init__(self):
        self.cents = self.tokens = 0   # when the question began
        self.begin()

    def begin(self):
        """A question is about to be asked."""
        self.most, self.had = self.cents, self.tokens   # the highest reading
        self.least = self.tokens   # with those of the requests that are over since
        self.reading = None     # (cents, tokens or None), if nothing has happened since
        self.direct = True      # whether it came with the events, and not from _look()
        self.worked = False     # whether LogiBot has done anything since the last reading
        self.waits = False      # whether the session does nothing until it gets the result of a lookup
        self.answers = set()    # the ids of the calls that were answered
        self.over = False       # whether the answer has come to its end
        self.cut = False        # whether it was stopped in the middle of its work
        self.doubt = ""

    def take(self, event):
        """The next event of the session."""
        kind = event.type
        if kind == "session.usage":
            self.read(event.usage)
        elif kind == "session.status_terminated":
            self.over = True
        elif kind == "session.status_idle":
            pause = event.stop_reason.type == "requires_action"
            # a result can be there before the pause for it, and then the session goes on at once
            self.waits = pause and not self.answers.issuperset(getattr(event.stop_reason, "event_ids", None) or ())
            self.over = not pause
        elif kind == "user.interrupt":   # who waited for a result and was stopped does nothing more
            self.cut = self.cut or not (self.over or self.waits)
            self.over = self.over or self.waits
        elif kind.startswith(("agent.", "span.", "session.status_", "user.")):
            self.goes_on()
            self.answers |= {getattr(event, name, None) for name in ("custom_tool_use_id", "tool_use_id")}
            used = getattr(event, "model_usage", None)   # a request to the model is over
            self.least += getattr(used, "output_tokens", None) or 0
            self.worked = self.worked or kind.startswith("agent.") or any(
                getattr(used, name, None) for name in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))

    def goes_on(self):
        self.over, self.waits, self.reading = False, False, None

    def read(self, usage):
        self.reading = None
        cost, tokens = getattr(usage, "list_cost", None), getattr(usage, "output_tokens", None)
        if cost is None:   # it can be missing at first
            return
        amount = getattr(cost, "amount", None)
        if not (isinstance(amount, str) and re.fullmatch(r"\d{1,9}", amount, re.ASCII) and getattr(cost, "currency", None) == "USD"
                and (tokens is None or type(tokens) is int and tokens >= 0)):
            self.doubt = self.doubt or "Anthropic gave a cost that makes no sense"
            return
        cents, known = int(amount), self.had if tokens is None else tokens
        if cents < self.most or known < self.had:
            self.doubt = self.doubt or "the cost of a conversation went down"
        elif (cents, known) == (self.most, self.had) and (self.worked or not self.direct) or tokens is not None and tokens < self.least:
            return   # it is an old one
        self.most, self.had, self.worked = max(self.most, cents), max(self.had, known), False
        self.reading = cents, tokens

    def bill(self, whole):
        """The bill of the question; whole=False if it did not come to its end by itself. Half a cent is
        added, since the cents of Anthropic are rounded. Less than what was held is believed only at the
        end of a whole answer, and if the cost came with it."""
        cost = (self.most - self.cents) * CENT + CENT // 2
        doubt = (self.doubt or ("" if self.over else "it did not come to its end") or ("" if self.reading else "Anthropic gave no cost")
                 or ("it was stopped in the middle of its work" if self.cut else ""))
        if doubt:
            return Bill(max(cost, HOLD), False, doubt)
        self.cents, self.tokens = self.most, self.had
        return Bill(cost if whole and self.direct else max(cost, HOLD), True)


def until(end, read):
    """The same way to read a stream, but only until this time. The client keeps to itself the signs of
    life ("ping") that Anthropic may send, so a stream without events could go on for ever."""
    def chunks(*args, **how):
        for chunk in read(*args, **how):
            if time.monotonic() > end:
                raise TooLong
            yield chunk
    return chunks


def settle(text, library, shown):
    """(parts, cited, lost): the answer as text and citations. A part is {"text"} or {"cite",
    "name", "title"}; cited holds the names in order, once each; lost, what was cited without
    being in ModernMath or without having been looked up (shown: what the lookups gave)."""
    parts, cited, lost, at = [], [], [], 0

    def write(t):
        if t:
            parts.append({"text": t})
    for m in CITATION.finditer(text):
        before = text[at:m.start()]
        at = m.end()
        item = library.find(m.group(1))
        key = library.key(item) if item else None
        if key is None or key not in shown:
            lost.append(m.group(1))
            write(before.rstrip(" "))
            continue
        write(before)
        parts.append({"cite": key, "name": library.called(item).split(" (")[0] if item[0] == "s" else key,
                      "title": library.called(item)})
        if key not in cited:
            cited.append(key)
    write(text[at:])
    return parts, cited, lost


class Conversation:
    """One reader's questions, in one session: a later question can refer to an earlier one."""

    def __init__(self, client, ids, library, host=""):
        self.client, self.ids, self.library = client, ids, library
        self.host = host      # the public server that began it, which deletes it again (public.py)
        self.session = None
        self.meter = Meter()  # of this session
        self.before = 0       # cents that the earlier sessions cost: a new one begins when one is stopped or full
        self.answered = 0     # questions that this session has answered
        self.full = False     # whether it can take no other
        self.seen = set()     # ids of the events already handled, over all questions
        self.shown = set()    # what the lookups have shown LogiBot
        self.reached = False  # whether something of the last question was sent that may cost something
        self.bill = NOTHING   # of the last question

    @property
    def dollars(self):
        """What all questions have cost so far, as Anthropic says it."""
        return (self.before + self.meter.most) / 100

    # -------------------------------------------------------------- the two lookups
    def look_up(self, name, given):
        """(text, whether it failed) of a call of one of LogiBot's tools."""
        try:
            if name == "search_modernmath":
                text, labels = self.library.search(given["queries"], given.get("kinds"), given.get("area"),
                                                   given.get("limit") or 12)
            elif name == "read_modernmath":
                text, labels = self.library.read(given["names"], bool(given.get("proofs")))
            else:
                return f"There is no tool {name}.", True
        except (KeyError, TypeError, ValueError, AttributeError) as err:
            return f"The call was not understood ({type(err).__name__}: {err}). Check its input.", True
        self.shown.update(labels)
        return text, False

    def step(self, name, given):
        """What a lookup is, in words for the reader."""
        def some(value):
            return [str(x) for x in value] if isinstance(value, list) else [str(value)]
        if name == "search_modernmath":
            return "Searching for " + ", ".join(f"“{q}”" for q in some(given.get("queries", ""))[:3])
        names = [self.library.called(i) for i in map(self.library.find, some(given.get("names", ""))) if i]
        return "Reading " + ("; ".join(names[:3]) + (" and more" if len(names) > 3 else "") if names else "ModernMath")

    # -------------------------------------------------------------- one question
    def ask(self, question):
        self.reached, self.bill = False, UNKNOWN
        try:
            yield from self._ask(question)
        except Exception as err:
            said = self._trouble(err)
            if said is None:
                raise
            yield said
        finally:   # also when the reader has gone
            self.bill = self._reckon()

    def _trouble(self, err):
        """What an error is in words for the reader, or None for a fault of this program."""
        import anthropic
        if isinstance(err, TooLong):
            return {"type": "error", "text": "LogiBot took too long and was stopped. Try a narrower question."}
        if isinstance(err, (anthropic.AuthenticationError, anthropic.PermissionDeniedError)):
            return {"type": "error", "ours": True, "text": "Claude did not accept the sign-in of this computer. " + SETUP}
        if isinstance(err, anthropic.RateLimitError):
            return {"type": "error", "text": "LogiBot is answering too many questions at once. Try again in a minute."}
        if isinstance(err, anthropic.APIStatusError):
            if self.answered and not self.reached and err.status_code in (400, 404):   # it is full, or somebody has deleted it
                self.session = None
                return {"type": "error", "text": "This conversation has ended. Ask again to start a new one."}
            return {"type": "error", "ours": True, "text": f"LogiBot could not answer (error {err.status_code}: {err.message})."}
        if isinstance(err, anthropic.APIConnectionError) or of_class(err, "TransportError"):
            return {"type": "error", "ours": True, "text": "LogiBot cannot be reached. Check the internet connection and try again."}
        if no_credentials(err):
            return {"type": "error", "ours": True, "text": SETUP + " This computer is not signed in to Claude."}

    def _ask(self, question):
        if self.session is None:
            self._begin()
        self.meter.begin()
        answer, draft, trouble = "", {}, ""
        for event in self._events(question):
            self.meter.take(event)
            kind = event.type
            if kind == "event_delta":
                draft[event.event_id] = draft.get(event.event_id, "") + (
                    getattr(getattr(event.delta, "content", None), "text", "") or "")
                yield {"type": "draft", "text": self._plain(draft[event.event_id])}
            elif kind == "agent.custom_tool_use":
                answer = ""   # what was said before a lookup is not the answer
                yield {"type": "step", "text": self.step(event.name, event.input)}
                self._reply(event)
            elif kind == "agent.message":
                answer = "".join(b.text for b in event.content if b.type == "text")
                yield {"type": "draft", "text": self._plain(answer)}
            elif kind == "session.error":
                trouble = getattr(event.error, "message", "") or "an error of the service"
            elif self.meter.over:
                self._look()
                self.answered += 1
                if kind == "session.status_terminated":
                    self.full = True
                    yield {"type": "error", "ours": True, "text": f"The conversation ended ({trouble or 'no reason given'}). Ask again to start a new one."}
                    return
                why = event.stop_reason.type
                if why == "budget_reached":
                    self.full = True
                    yield {"type": "error", "text": "This conversation has reached its limit. Ask again to start a new one."}
                elif getattr(event, "stop_details", None):
                    yield {"type": "error", "text": "LogiBot cannot help with this question."}
                elif not answer.strip():
                    yield {"type": "error", "ours": True, "text": f"LogiBot gave no answer ({trouble or why})."}
                else:
                    said, gap = GAP.subn("", answer)
                    parts, cited, lost = settle(said, self.library, self.shown)
                    yield {"type": "answer", "parts": parts, "cited": cited, "lost": lost, "gap": gap > 0,
                           "dollars": self.dollars}
                return

    # -------------------------------------------------------------- what may cost money, and what it has cost
    def _once(self, send):
        """Does what may cost money, and never twice. The question counts as sent from now on, unless
        it is certain that nothing has happened."""
        before, self.reached = self.reached, True
        try:
            return send(self.client.with_options(max_retries=0).beta.sessions)
        except Exception as err:
            if refused(err):
                self.reached = before
            raise

    def _again(self):
        """For what can be repeated without harm."""
        return self.client.with_options(max_retries=2, timeout=AGAIN).beta.sessions

    def _begin(self):
        new = self._once(lambda sessions: sessions.create(
            **self.ids, title="LogiBot search", metadata={"host": self.host} if self.host else {},
            budget={"type": "limit", "max_list_cost": {"amount": str(BUDGET), "currency": "USD"}}))
        self.before += self.meter.most
        self.session, self.meter, self.answered, self.full = new.id, Meter(), 0, False
        self.reached = new.status != "idle"   # an idle session costs nothing until it is asked something

    def _reckon(self):
        """The bill of the question. The session is left unless it is at rest and its cost is known: the
        next question then starts another, so that it is not answered by what still goes on here."""
        if not self.reached:
            return NOTHING
        if self.session is None:
            return Bill(HOLD, False, "it was not possible to tell whether a conversation began")
        whole = self.meter.over
        if not whole:
            self._stop()
        self._look()
        bill = self.meter.bill(whole)
        if self.full or not (whole and bill.sure):
            self.session = None
        return bill

    def _look(self):
        """Asks for the cost, if the answer is over and its cost did not come with it."""
        meter = self.meter
        if not meter.over or meter.doubt or meter.reading:
            return
        meter.direct = False
        for wait in LOOKS:
            time.sleep(wait)
            try:
                found = self._again().retrieve(self.session)
            except Exception as err:
                if not passing(err):
                    break
                continue
            if found.status in ("idle", "terminated"):
                meter.read(found.usage)
                if meter.doubt or meter.reading:
                    return
        meter.doubt = "Anthropic did not say what it has cost"

    def _stop(self):
        """Brings the answer to its end. What a request to the model costs that is broken off, nobody
        says. So the answer has REST seconds to come to its end by itself, or to a lookup, of which it
        gets no result; only then is it stopped in the middle. It has ended if the history of the session
        has the question, and then the end of its answer, or a pause and the request to stop, and nothing more."""
        meter, end, told = self.meter, time.monotonic() + REST, False
        most, doubt = meter.most, meter.doubt
        while True:
            meter.begin()
            hopeless = False
            try:
                past = [e for e in self._again().events.list(self.session) if e.processed_at]
                questions = [n for n, e in enumerate(past) if e.type == "user.message"]
                if len(questions) > self.answered:   # the earlier ones, and this one
                    for e in past[questions[self.answered]:]:
                        meter.take(e)
            except Exception as err:
                hopeless = not passing(err)
            late = hopeless or time.monotonic() > end
            if meter.over or told and late:
                break
            if not told and (meter.waits or late):
                try:
                    self._send({"type": "user.interrupt"})
                except Exception:   # it may have ended by itself, and stops at its budget in any case
                    pass
                told, end = True, time.monotonic() + ENDING
            time.sleep(1)
        if meter.over and meter.most < most:
            doubt = doubt or "the cost of a conversation went down"
        meter.most, meter.doubt = max(meter.most, most), doubt or meter.doubt

    @staticmethod
    def _plain(text):
        """A draft without the marks of its citations, whole or just begun."""
        return re.sub(r"\s*\[\[[^\]]*\]?$|\s*\[$", "", re.sub(r"\s*" + CITATION.pattern, "", text))

    def _reply(self, call):
        allowed = getattr(call, "evaluated_permission", None)
        self.meter.goes_on()
        if allowed == "allow":
            text, failed = self.look_up(call.name, call.input)
            self._send({"type": "user.custom_tool_result", "custom_tool_use_id": call.id,
                        "content": [{"type": "text", "text": text}], "is_error": failed})
        elif allowed == "ask":   # agent.md allows both tools, so nothing should wait for a person
            event = {"type": "user.tool_confirmation", "tool_use_id": call.id, "result": "deny"}
            self._once(lambda sessions: sessions.events.send(self.session, events=[event]))

    def _send(self, event):
        """Sends what can be sent twice: a second result for the same call has no effect, and neither
        has a second request to stop."""
        self._again().events.send(self.session, events=[event])

    def _events(self, question):
        """The events of the turn, each once. The stream is opened before the question is sent, so
        that nothing is missed; when it breaks, it is opened again and the events of the
        meantime are read from the history of the session. The question itself is sent once."""
        events = self._again().events
        message = {"type": "user.message", "content": [{"type": "text", "text": question}]}
        end = time.monotonic() + PATIENCE
        sent, broken = False, 0
        while True:
            try:
                with events.stream(self.session, event_deltas=["agent.message"], timeout=SILENCE) as stream:
                    stream.response.iter_bytes = until(end, stream.response.iter_bytes)
                    if not sent:
                        self._once(lambda sessions: sessions.events.send(self.session, events=[message]))
                        sent = True
                    else:
                        past = [e for e in events.list(self.session) if e.processed_at]
                        answered = {getattr(e, "custom_tool_use_id", None) for e in past}
                        for e in past:
                            if e.id not in self.seen:
                                self.seen.add(e.id)
                                if e.id not in answered:
                                    yield e
                    for e in stream:
                        if time.monotonic() > end:
                            raise TooLong
                        name = getattr(e, "id", None)
                        if name is not None:   # the previews of a message have no id
                            if name in self.seen:
                                continue
                            if getattr(e, "processed_at", None):
                                self.seen.add(name)
                        yield e
            except Exception as err:
                if not sent or not passing(err):
                    raise
            broken += 1
            if time.monotonic() > end:
                raise TooLong
            time.sleep(min(broken, 3))
