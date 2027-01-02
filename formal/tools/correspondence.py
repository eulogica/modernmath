"""Inputs for human review. A clause inventory is a proposal, never an approval.

A program can check that a record is complete, current and in order. It cannot tell who
wrote it: a maintainer verifies the identity and the independence of the reviewer. The one
thing it knows is that an author of the Lean code is not independent."""
import datetime as dt
import json
import re
import unicodedata

import certificate_checks as cc


# A name made only of these words is a placeholder or a program. Some are also names of
# people (Claude Chevalley), so one of them alone rules out nothing.
NOT_A_PERSON = set("""your name reviewer unknown pending tbd todo na none anonymous test example
    human person editor maintainer ai bot agent assistant model language the an by and
    claude code opus sonnet haiku fable gemini pro flash mistral llama grok deepseek aristotle
    copilot codex devin mini turbo preview version""".split())
# No person's name has one of these words.
PROGRAM = re.compile(r"(?:chat)?gpt.*|openai|anthropic|llm|.*\[bot\]")
DECISIONS = ("pending", "approved", "rejected", "withdrawn")


def named(name):
    """Whether a text can be the name of a person."""
    if not isinstance(name, str) or re.search(r"[<>\[\]|\n]", name):
        return False
    words = [w for w in re.split(r"[\s(),;:/&@_+-]+", name.casefold().replace("n/a", "na")) if w]
    letters = [w for w in words if any(c.isalpha() for c in w)]
    return (bool(letters) and not all(w.strip(".") in NOT_A_PERSON for w in letters)
            and not any(PROGRAM.fullmatch(w.strip(".")) for w in letters))


def day(record):
    """The date of a record, or None unless it is a past or present YYYY-MM-DD."""
    text = str(record.get("date", ""))
    try:
        date = dt.date.fromisoformat(text)
    except ValueError:
        return None
    return date if text == date.isoformat() and date <= dt.datetime.now(dt.timezone.utc).date() else None


def person(record):
    return (named(record.get("reviewer")) and day(record) is not None
            and record.get("decision") == "approved" and record.get("scope") == "full"
            and record.get("independent") is True)


def words(name):
    """The words of a name, without accents, case and punctuation."""
    plain = "".join(c for c in unicodedata.normalize("NFKD", name.casefold()) if not unicodedata.combining(c))
    return re.findall(r"[^\W\d_]+", plain)


def same_name(a, b):
    """Whether two names can be of one person: the words of the shorter are all in the longer,
    in any order, and an initial stands for a word. When in doubt, yes."""
    short, rest = sorted((words(a), words(b)), key=len)
    for w in sorted(short, key=len, reverse=True):
        found = [v for v in rest if v == w] or [v for v in rest if v[0] == w[0] and 1 in (len(v), len(w))]
        if not found:
            return False
        rest.remove(found[0])
    return True


def authors(root, item):
    """The authors that the module and the local files that it imports name in their headers."""
    names = set()
    for p in cc.local_inputs(root, {"formal/lean/" + item["file"]}, all_defs=False):
        text = cc.local_file(root, p).read_text(encoding="utf-8")
        line = re.search(r"(?m)^Authors?:[ \t]*(.+(?:\n[ \t]+\S.*)*)", text)
        if line:
            names.update(n for n in re.split(r",|\band\b", line[1]) if words(n))
    return names


def latest(records):
    """The record that decides, the last, or None when an earlier one has a later date: then
    the order of the file and the dates disagree, and a person has to say which holds."""
    if not records or any(day(r) and (day(records[-1]) or dt.date.min) < day(r) for r in records[:-1]):
        return None
    return records[-1]


def inventory(root):
    data = cc.read_json(cc.local_file(root, "formal/native-coverage.json"))
    cc.require(isinstance(data, dict), "invalid native coverage inventory")
    return data


def mapping(row, entry, label, targets):
    if not isinstance(row, dict) or row.get("label") != label or row.get("entry") != entry:
        return False
    clauses, gaps = row.get("targets"), row.get("gaps")
    return (isinstance(clauses, dict) and bool(clauses) and set(clauses) == set(targets)
            and isinstance(gaps, list)
            and all(isinstance(s, str) and s.strip() for s in [*clauses.values(), *gaps]))


def coverage(cert, rows, links):
    """The page can still be partial when every selected target passed."""
    row = rows.get(cert["tag"])
    names = {d["decl"] for d in cert["certified"]} | set(cert["not_yet_proved"])
    if not mapping(row, cert["entry"], cert["label"], names):
        return "unmapped"
    if row["gaps"] or cert["coverage"] != "full" or any(
            l["source"] == "modernmath" and l["match"] not in {"same", "general"}
            for l in links.get(cert["label"], [])):
        return "partial"
    return "mapped"


def editions(entry):
    return [f"latex/entries/{entry}.tex", f"myst/{entry}.md"]


def entry_of(root, label):
    """The entry whose LaTeX source states a label."""
    entries = root / "latex/entries"
    found = [p.relative_to(entries).with_suffix("").as_posix() for p in sorted(entries.rglob("*.tex"))
             if r"\label{" + label + "}" in p.read_text(encoding="utf-8")]
    cc.require(len(found) == 1, f"{label} is not the label of one entry")
    return found[0]


def definition_entries(root, item):
    """The pages that a definition of Defs/ serves: those of the labels that it names, and
    that of the statement file with its path."""
    challenge = "ModernMath.Statements." + ".".join(
        item["file"].removeprefix("ModernMath/Defs/").removesuffix(".lean").split("/"))
    comparator = root / "formal/lean/comparator"
    found = {p.relative_to(comparator).with_suffix("").as_posix() for p in comparator.rglob("*.json")
             if cc.read_json(p).get("challenge_module") == challenge}
    found |= {entry_of(root, label) for label in item["labels"]}
    cc.require(bool(found), "no page for this definition")
    return found


def context(root, item):
    """Bind the review to the module, the local files that it imports, the pins and both
    source editions. Proof-only changes do not change the context of a statement, and
    neither does a file of definitions that it does not import."""
    file = "formal/lean/" + item["file"]
    files = {"formal/lean/" + p for p in ("lakefile.toml", "lake-manifest.json", "lean-toolchain")}
    files.update(cc.local_inputs(root, {file}, all_defs=False))
    record = {"file": file, "decl": item["decl"]}
    if item["file"].startswith("ModernMath/Defs/"):
        for entry in definition_entries(root, item):
            files.update(editions(entry))
    if item["file"].startswith("ModernMath/Statements/"):
        cc.require(len(item["labels"]) == 1, "need a unique label for this statement")
        label = item["labels"][0]
        registry = cc.local_file(root, "latex/tags").read_text(encoding="utf-8")
        tags = [tag for tag, target in cc.registry(registry) if target == label]
        cc.require(len(tags) == 1, "unbound label")
        tag = tags[0]
        cc.bind_tag(registry, tag, label)
        row = inventory(root).get(tag)
        cc.require(isinstance(row, dict) and cc.matches(cc.ENTRY, row.get("entry")),
                   "missing or invalid page mapping")
        entry = row["entry"]
        config = cc.read_json(cc.local_file(root, "formal/lean/comparator/" + entry + ".json"))
        cc.require(cc.module_file(config["challenge_module"], "Statements") == file,
                   "statement file does not match its page")
        stmts = cc.declarations(cc.local_file(root, file).read_text(encoding="utf-8"))
        names = {n for n, (l, _) in stmts.items() if l == label}
        cc.require(item["decl"] in names and mapping(row, entry, label, names),
                   "native coverage inventory disagrees with the statement file")
        tex, md = editions(entry)
        cc.require(r"\label{" + label + "}" in cc.local_file(root, tex).read_text(encoding="utf-8")
                   and re.search(r"(?m)^:label:\s*" + re.escape(label.replace(":", "-")) + r"\s*$",
                                 cc.local_file(root, md).read_text(encoding="utf-8")),
                   "missing label in a source edition")
        files.update([tex, md])
        references = row.get("also_read", [])
        cc.require(isinstance(references, list), "invalid supporting page list")
        for page in references:
            cc.require(cc.matches(cc.ENTRY, page), "invalid supporting page")
            files.update(editions(page))
        record.update(tag=tag, mapping=row)
    record["inputs"] = {p: cc.digest(cc.local_file(root, p).read_text(encoding="utf-8"))
                        for p in sorted(files)}
    return cc.digest(json.dumps(record, sort_keys=True, ensure_ascii=False))


def approved(root, item, review):
    if (not person(review) or review.get("source") != "modernmath"
            or review.get("file") != item["file"]
            or not item["sha256"] or review.get("sha256") != item["sha256"]):
        return False
    try:
        return (review.get("context_sha256") == context(root, item)
                and not any(same_name(review["reviewer"], a) for a in authors(root, item)))
    except (KeyError, TypeError, ValueError, OSError):
        return False


def review_problems(records):
    """Records of formal/reviews.yaml that the ledger could not use, or could misread."""
    out = []
    for i, r in enumerate(records, 1):
        where = f"formal/reviews.yaml, record {i}"
        if not isinstance(r, dict) or not isinstance(r.get("decl"), str):
            out.append(f"{where}: a record is a mapping that names its declaration (decl)")
            continue
        if r.get("source") not in ("modernmath", "tauceti"):
            out.append(f"{where}: source must be modernmath or tauceti")
        if not named(r.get("reviewer")):
            out.append(f"{where}: give the name of the person who made the review")
        if day(r) is None:
            out.append(f"{where}: give the date of the review as YYYY-MM-DD, not in the future")
        if r.get("source") == "modernmath":
            if not r.get("file"):
                out.append(f"{where}: give the file of the declaration, under formal/lean")
            if r.get("decision") not in DECISIONS:
                out.append(f"{where}: decision must be one of {', '.join(DECISIONS)}")
    return out


def problems(root, native, records):
    """Where native-coverage.json disagrees with the tags, the statement files and the pages,
    and where a definition or statement of the library has no context to review it in."""
    out = review_problems(records)
    rows, used = inventory(root), set()
    tags = {label: tag for tag, label in
            cc.registry(cc.local_file(root, "latex/tags").read_text(encoding="utf-8"))}
    homes = {}
    for it in native:
        if it["file"].startswith("ModernMath/Defs/"):
            for label in it["labels"]:
                homes.setdefault("formal/lean/" + it["file"], set()).add(label)
    for it in native:
        if not it["file"].startswith(("ModernMath/Defs/", "ModernMath/Statements/")):
            continue
        try:
            context(root, it)
        except (KeyError, TypeError, ValueError, OSError) as e:
            out.append(f"{it['file']}, {it['decl']}: {e}")
            continue
        if it["file"].startswith("ModernMath/Statements/"):
            tag = tags[it["labels"][0]]
            used.add(tag)
            row = rows[tag]
            read = {row["entry"], *row.get("also_read", [])}
            inputs = cc.local_inputs(root, {"formal/lean/" + it["file"]}, all_defs=False)
            for label in sorted({l for f in inputs for l in homes.get(f, ())}):
                if label in tags and entry_of(root, label) not in read:
                    out.append(f"formal/native-coverage.json, {tag}: also_read lacks "
                               f"{entry_of(root, label)}, the page of {label}, which a definition names")
    out += [f"formal/native-coverage.json, {tag}: no statement of formal/lean has this tag"
            for tag in sorted(set(rows) - used)]
    return sorted(set(out))
