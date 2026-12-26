# LogiBot: a pilot of smart search

LogiBot is an AI agent that takes a question in the reader's own words ("how likely is it that
nobody gets their own hat back?"), looks it up in ModernMath, and answers in a few sentences
with links to the results it used. The search of the site needs every word of the question to
be in the result; LogiBot works out what the reader means and searches for that.

This is a pilot. It was online at <https://ask.modernmath.com/logibot/> on 26 December 2026, and was taken
offline the same day. It still runs on your own computer, as set up below; the last section is about the
one online.

## How it works

1. The page (`page.html`) shows the matches of today's search as you type. When you press
   Enter, the question goes to LogiBot.
2. LogiBot is a [Claude Managed Agent](https://platform.claude.com/docs/en/managed-agents/overview)
   (beta): Anthropic runs it, and `agents/logibot/agent.md` describes it. It can do two
   things, search and read ModernMath. It has no files, no shell and no web.
3. Both lookups are done here, by `library.py`. It finds results with the index that
   `latex/tools/search.py` writes for the site, and gives LogiBot their LaTeX sources to
   read. So LogiBot sees the pages of this checkout and nothing else.
4. A reference in the answer becomes a link only if ModernMath has the result and LogiBot
   looked it up in that conversation. Any other reference is taken out, and the page says so.
   This checks the references, not the sentences around them: read the result itself.

| File | What it is |
|------|------------|
| `agents/logibot/agent.md`, `environment.yaml` | LogiBot: its model, its two tools, its instructions |
| `library.py` | the two lookups; `python tools/logibot/library.py search "hall marriage"` tries them |
| `agent.py` | a conversation with LogiBot: runs the lookups, checks the references |
| `server.py`, `page.html` | the page: for this computer only, or with `--public` for everybody |
| `public.py`, `privacy.html` | for everybody: the limits, what is deleted when, and the notice that says so |
| `ledger.py` | for everybody: what was spent and is held, and the pause when a cost is not known |
| `online/` | the server for everybody: its settings, its installation and a guide |
| `pictures/` | LogiBot as a capybara, after that of <https://logicartificialis.org>: with its sapphire (`capybara.webp`, `found.webp`), searching, with nothing found, and its face |
| `questions.json`, `evaluate.py`, `today.mjs` | thirty questions with their answers, and the comparison |

The tests are in `latex/tools/tests`: `test_logibot.py`, and for the money `test_logibot_money.py` and
`test_logibot_bill.py`. Those of the conversations need the package `anthropic`, and are skipped
without it. None of them calls Claude.

## Set LogiBot up

Run these once, from the root of the repository.

1. Install the Python package:

   ```sh
   python -m pip install -r tools/logibot/requirements.txt
   ```

2. Install `ant`, the command-line tool of the Claude Platform. On macOS, Linux and WSL,
   follow its [quickstart](https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart).
   On Windows, take the `windows` zip from its
   [releases](https://github.com/anthropics/anthropic-cli/releases) (`amd64` on most
   computers) and put `ant.exe` in a folder of your `PATH`.

3. Sign in. This needs an account of the Claude Console, which is separate from claude.ai
   and pays for what LogiBot uses:

   ```sh
   ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
   ```

4. Create LogiBot. The first `ant apply` shows what would be made and makes nothing; the
   second asks before it creates the agent and its environment:

   ```sh
   cd tools/logibot
   ant apply --dry-run -v agents/logibot/agent.md agents/logibot/environment.yaml
   ant apply agents/logibot/agent.md agents/logibot/environment.yaml
   cd ../..
   ```

   This writes `claude-lock.json`, with the ids of the two and of your organisation, and no
   secret. This repository is public, so `.gitignore` leaves the file out; take it out of there
   if you want the ids to be public too. Without the file, another computer creates an agent of its own.

After a change to `agent.md`, run the second `ant apply` again.

## Use it

```sh
python tools/logibot/server.py
```

Then open <http://127.0.0.1:8770/logibot/>. The first start builds the index, in under a
minute. Until LogiBot is set up, the page shows the matches for your words alone and says
what is missing.

## Is it better?

`python tools/logibot/evaluate.py` compares, on `questions.json`, the search of today with
the ranking of `library.py`, which is LogiBot's first look. It is free. With `--logibot`, or
`--logibot 5` for the first five questions, it asks LogiBot too, which costs money.

On 26 December 2026 (commit 5391746e), of the 26 questions that ModernMath answers, the
right result was

| | first | among the first five | among ten |
|---|---|---|---|
| in the search of today | 1 | 1 | 1 |
| in the ranking of `library.py` | 4 | 10 | 11 |
| among what LogiBot cited | 21 | 26 | 26 |

All were given the question as it stands. The search of today is made for names and terms,
not for such questions. The four other questions have no answer in ModernMath; LogiBot said so
each time.

The median answer took 9 seconds and the slowest 15. Thirty questions chosen by the authors of the
pilot are not the questions of readers: `_site/logibot-pilot/questions.jsonl` collects those.

When ModernMath does not answer a question, LogiBot ends with a mark, `[[none]]`, which the page
takes out and shows as a shrug. The record of the question then has `"gap": true`, so that the
record is also a list of what readers looked for in vain. The mark is newer than the comparison:
it has been tried on one gap and on one question that is no gap.

## What it costs

LogiBot uses Claude Opus 5.6, at list prices $4 for a million tokens read and $20 for a
million written, and $0.08 for each hour that a conversation is running. `evaluate.py
--logibot` prints what its questions cost. The thirty cost $1.53 together, 2 to 8 cents each; another
question, which took six lookups, cost 16 cents. Anthropic gives the cost of a conversation in whole cents, so a greeting
counts as nothing. Two limits hold, and both can be passed by what was already under way:

* one conversation stops at $0.50 (`BUDGET` in `agent.py`). Anthropic looks at this between two
  requests to the model, so the request that passes the limit is still finished and paid for;
* one run of the server asks nothing more once it has cost $5 (`server.py --limit 5`).

## What is kept

* **At Anthropic:** the transcript of each conversation, until you delete it in the Claude
  Console. Claude Opus 5.6 needs an organisation that lets Anthropic keep data for 30 days.
* **On this computer:** each question of the pilot, what LogiBot looked up and cited, the time and the
  cost, in `_site/logibot-pilot/questions.jsonl`. Git ignores the folder. Copy the file
  before you delete `_site`.

## For everybody

modernmath.com is a set of files on GitHub Pages. It has no server, and a key for Claude cannot be
put in a page. So the public LogiBot needs a small server of its own. `server.py --public` is made for
it: limits for each visitor, day and month, questions and conversations that are deleted by
themselves, and a notice for readers (`privacy.html`). [online/README.md](online/README.md) says how to
set that server up and look after it, and what its limits do not promise. It answers only if
`LOGIBOT_ENABLE_PAID` is 1, and gives the search alone otherwise. To try the same on this computer (in
PowerShell, `$env:LOGIBOT_ENABLE_PAID = 1` comes first, on a line of its own):

```sh
LOGIBOT_ENABLE_PAID=1 python tools/logibot/server.py --public http://localhost:8771 --port 8771 --search _site/logibot-pilot --data _site/logibot-public --per-day 1
```

Then open <http://localhost:8771/logibot/>.
