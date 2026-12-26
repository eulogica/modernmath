#!/usr/bin/env python3
"""How well ModernMath answers the questions of questions.json, asked as a reader would.

Each question names the statements or pages that answer it ("want"), or none, if
ModernMath has no answer. Three ways of answering are compared:

  today     the search box of the site, given the question as it is (needs node);
  library   the ranking of library.py, given the question as it is: LogiBot's first look;
  logibot   LogiBot itself, with --logibot: this calls the Claude API and costs money.

For the first two, the table gives the place of the first right answer among ten. For
LogiBot it is the place among what it cited. Where ModernMath has no answer, LogiBot should say
so, and may point to the nearest thing; only a person can judge that, so its words are printed.

Usage:
  python tools/logibot/evaluate.py                 today and library: free, a few seconds
  python tools/logibot/evaluate.py --logibot       all thirty questions
  python tools/logibot/evaluate.py --logibot 5     the first five
  python tools/logibot/evaluate.py --logibot 6-30  the sixth to the thirtieth

The answers of LogiBot are kept in full in _site/logibot-pilot/evaluation.json.
"""
import json
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import library as lib

QUESTIONS = lib.HERE / "questions.json"
AT_ONCE = 4   # sessions of LogiBot at the same time


def place(found, want):
    """The place of the first right answer, from 1; 0 if it is not there."""
    return next((n for n, x in enumerate(found, 1) if x in want), 0)


def today(questions):
    out = subprocess.run(["node", str(lib.HERE / "today.mjs")], check=True, capture_output=True, encoding="utf-8",
                         input=json.dumps(dict(site=str(lib.SITE), queries=[q["ask"] for q in questions])))
    return json.loads(out.stdout)


def by_library(library, questions):
    return [library.search(q["ask"], limit=10)[1] for q in questions]


def by_logibot(library, questions):
    """[(what it cited, seconds, dollars, its words, whether it reports a gap)]"""
    import agent
    try:
        client, ids = agent.connect()
    except agent.NotReady as err:
        sys.exit(str(err))

    def one(q):
        start = time.monotonic()
        last = {}
        for event in agent.Conversation(client, ids, library).ask(q["ask"]):
            if event["type"] in ("answer", "error"):
                last = event
        if last.get("type") != "answer":
            return [], time.monotonic() - start, 0.0, f"Error: {last.get('text', 'no answer')}", False
        said = "".join(p.get("text") or f"[{p['name']}]" for p in last["parts"])
        return last["cited"], time.monotonic() - start, last["dollars"], said, last["gap"]
    with ThreadPoolExecutor(AT_ONCE) as pool:
        return list(pool.map(one, questions))


def summary(name, places):
    n = len(places)
    return (f"{name}: first {sum(p == 1 for p in places)}/{n}, among the first five "
            f"{sum(0 < p <= 5 for p in places)}/{n}, among ten {sum(p > 0 for p in places)}/{n}")


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    questions = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    live = "--logibot" in argv
    few = [m for a in argv if (m := re.fullmatch(r"(?:(\d+)-)?(\d+)", a))]
    if few:
        questions = questions[int(few[0][1] or 1) - 1:int(few[0][2])]
    library = lib.ready()
    lost = [w for q in questions for w in q["want"] if library.find(w) is None]
    if lost:
        sys.exit("questions.json names what ModernMath does not have: " + ", ".join(lost))
    ways = {"today": today(questions), "library": by_library(library, questions)}
    if live:
        runs = by_logibot(library, questions)
        ways["logibot"] = [r[0] for r in runs]
        (lib.SITE / "evaluation.json").write_text(json.dumps(
            [dict(ask=q["ask"], want=q["want"], cited=r[0], seconds=round(r[1], 1), dollars=r[2], gap=r[4], answer=r[3])
             for q, r in zip(questions, runs)], ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print("  ".join(f"{w:>8}" for w in ways) + "  question")
    for i, q in enumerate(questions):
        row = []
        for w, found in ways.items():
            if q["want"]:
                row.append(str(place(found[i], q["want"]) or "–"))
            else:
                row.append("read" if w == "logibot" else f"({len(found[i])})")
        print("  ".join(f"{c:>8}" for c in row) + f"  {q['ask']}")
    print()
    held = [i for i, q in enumerate(questions) if q["want"]]
    for w, found in ways.items():
        print(summary(w, [place(found[i], questions[i]["want"]) for i in held]))
    if live:
        print("\nModernMath has no answer to these. Does LogiBot say so?")
        for q, r in zip(questions, runs):
            if not q["want"]:
                print(f"\n  {q['ask']}\n  {r[3]}")
        wrong = [q["ask"] for q, r in zip(questions, runs) if r[4] == bool(q["want"]) and not r[3].startswith("Error: ")]
        print("\nGaps reported " + ("as they are." if not wrong else "wrongly for: " + "; ".join(wrong)))
        failed = [(q, r) for q, r in zip(questions, runs) if q["want"] and r[3].startswith("Error: ")]
        if failed:
            print("\nNo answer came to these:")
            for q, r in failed:
                print(f"\n  {q['ask']}\n  {r[3]}")
        print()
        seconds = sorted(r[1] for r in runs)
        print(f"logibot: {seconds[len(seconds) // 2]:.0f} s for the median question, {seconds[-1]:.0f} s for the "
              f"slowest; ${sum(r[2] for r in runs):.2f} at list prices for {len(runs)} questions")


if __name__ == "__main__":
    main(sys.argv[1:])
