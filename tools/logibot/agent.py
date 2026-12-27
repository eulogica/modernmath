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
"""
import json
import os
import re
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOCK = Path(os.environ.get("LOGIBOT_LOCK") or HERE / "claude-lock.json")    # written by "ant apply", with the ids
KEY = "anthropic-key"               # on a server, the credential of its systemd unit with the API key
AGENT = "/agents/logibot/agent.md"  # the lock file names both from its own folder: ./agents/..., or ../agents/... in online/
ENVIRONMENT = "/agents/logibot/environment.yaml"
BUDGET = 50        # US cents, at list prices, for one conversation
PATIENCE = 180     # seconds for one answer
SILENCE = 45       # seconds without an event before the stream is opened again
CITATION = re.compile(r"\[\[([^\[\]\n]{1,120})\]\]")
GAP = re.compile(r"\s*\[\[none\]\]")

SETUP = "LogiBot is not set up on this computer yet: see “Set LogiBot up” in tools/logibot/README.md."


class TooLong(Exception):
    """There was no answer in PATIENCE seconds."""


class NotReady(Exception):
    """LogiBot cannot answer on this computer yet; the text says what is missing."""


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
    key = Path(folder, KEY) if folder else None
    if key and key.is_file():
        return anthropic.Anthropic(api_key=key.read_text(encoding="utf-8").strip()), ids
    return anthropic.Anthropic(), ids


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
        self.seen = set()     # ids of the events already handled, over all questions
        self.shown = set()    # what the lookups have shown LogiBot
        self.dollars = 0.0    # over all sessions: a new one begins when one is stopped or full
        self.before = 0.0     # what the earlier sessions cost
        self.reached = False  # whether the last question was sent, so that it may have cost something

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
        import anthropic
        self.reached = False
        try:
            yield from self._ask(question)
        except (anthropic.AuthenticationError, anthropic.PermissionDeniedError):
            yield {"type": "error", "ours": True, "text": "Claude did not accept the sign-in of this computer. " + SETUP}
        except anthropic.RateLimitError:
            yield {"type": "error", "text": "LogiBot is answering too many questions at once. Try again in a minute."}
        except anthropic.APIStatusError as err:
            if err.status_code == 404 and self.session:   # somebody has deleted it at Anthropic
                self.session, self.reached = None, False
                yield {"type": "error", "text": "This conversation has ended. Ask again to start a new one."}
                return
            yield {"type": "error", "ours": True, "text": f"LogiBot could not answer (error {err.status_code}: {err.message})."}
        except anthropic.APIConnectionError:
            yield {"type": "error", "ours": True, "text": "LogiBot cannot be reached. Check the internet connection and try again."}
        except TooLong:
            self.stop()
            yield {"type": "error", "text": "LogiBot took too long and was stopped. Try a narrower question."}
        except GeneratorExit:   # the reader has gone
            self.stop()
            raise
        except TypeError as err:   # how the client says that it has no credentials
            if "authentication" not in str(err):
                raise
            yield {"type": "error", "ours": True, "text": SETUP + " This computer is not signed in to Claude."}

    def _ask(self, question):
        if self.session is None:
            self.before = self.dollars
            self.session = self.client.beta.sessions.create(
                **self.ids, title="LogiBot search", metadata={"host": self.host} if self.host else {},
                budget={"type": "limit", "max_list_cost": {"amount": str(BUDGET), "currency": "USD"}}).id
        answer, draft, trouble = "", {}, ""
        for event in self._events(question):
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
            elif kind == "session.usage" and event.usage.list_cost:
                self.dollars = self.before + int(event.usage.list_cost.amount) / 100
            elif kind == "session.error":
                trouble = getattr(event.error, "message", "") or "an error of the service"
            elif kind == "session.status_terminated":
                self.session = None
                yield {"type": "error", "ours": True, "text": f"The conversation ended ({trouble or 'no reason given'}). Ask again to start a new one."}
                return
            elif kind == "session.status_idle":
                why = event.stop_reason.type
                if why == "requires_action":
                    continue
                if why == "budget_reached":
                    self.session = None
                    yield {"type": "error", "text": "This conversation has reached its limit. Ask again to start a new one."}
                elif getattr(event, "stop_details", None):
                    yield {"type": "error", "text": "LogiBot cannot help with this question."}
                elif not answer.strip():
                    yield {"type": "error", "ours": True, "text": f"LogiBot gave no answer ({trouble or why})."}
                else:
                    said, gap = GAP.subn("", answer)
                    parts, cited, lost = settle(said, self.library, self.shown)
                    yield {"type": "answer", "parts": parts, "cited": cited, "lost": lost, "gap": gap > 0,
                           "dollars": self._cost()}
                return

    def stop(self):
        """Stops what the session is doing and leaves it: the next question starts another, so
        that it is not answered by what is still going on here."""
        session, self.session = self.session, None
        if session:
            try:
                self.client.beta.sessions.events.send(session, events=[{"type": "user.interrupt"}])
            except Exception:   # it stops at its budget in any case
                pass

    @staticmethod
    def _plain(text):
        """A draft without the marks of its citations, whole or just begun."""
        return re.sub(r"\s*\[\[[^\]]*\]?$|\s*\[$", "", re.sub(r"\s*" + CITATION.pattern, "", text))

    def _reply(self, call):
        allowed = getattr(call, "evaluated_permission", None)
        if allowed == "allow":
            text, failed = self.look_up(call.name, call.input)
            self._send({"type": "user.custom_tool_result", "custom_tool_use_id": call.id,
                        "content": [{"type": "text", "text": text}], "is_error": failed})
        elif allowed == "ask":   # agent.md allows both tools, so nothing should wait for a person
            self._send({"type": "user.tool_confirmation", "tool_use_id": call.id, "result": "deny"})

    def _send(self, event):
        self.client.beta.sessions.events.send(self.session, events=[event])

    def _cost(self):
        """What the conversation has cost so far, in dollars at list prices."""
        try:
            cost = self.client.beta.sessions.retrieve(self.session).usage.list_cost
            if cost:
                self.dollars = self.before + int(cost.amount) / 100
        except Exception:   # the answer matters more than its price
            pass
        return self.dollars

    def _events(self, question):
        """The events of the turn, each once. The stream is opened before the question is sent, so
        that nothing is missed; when it breaks, it is opened again and the events of the
        meantime are read from the history of the session."""
        import anthropic
        events = self.client.beta.sessions.events
        end = time.monotonic() + PATIENCE
        sent, broken = False, 0
        while True:
            try:
                with events.stream(self.session, event_deltas=["agent.message"], timeout=SILENCE) as stream:
                    if not sent:
                        self.reached = True
                        self._send({"type": "user.message", "content": [{"type": "text", "text": question}]})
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
            except anthropic.APIError as err:
                status = getattr(err, "status_code", None) or 500
                if not sent or (400 <= status < 500 and status not in (408, 409, 429)):
                    raise   # asking again would not help
            broken += 1
            if time.monotonic() > end:
                raise TooLong
            time.sleep(min(broken, 3))
