"""Write the SQLite edition of the generated ModernMath graph.

The dependency view has one row per ordered pair. The edge table retains each
declared use, including the number of the proof in which it occurs. Positions in
the reading order and indices of proofs of the same statement start at one.
"""

import re
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory


SCHEMA = """
PRAGMA foreign_keys = ON;
PRAGMA user_version = 2;
CREATE TABLE build (
    commit_id TEXT PRIMARY KEY NOT NULL,
    source TEXT NOT NULL,
    credit TEXT NOT NULL,
    licence TEXT NOT NULL,
    scope TEXT NOT NULL CHECK (scope IN ('pilot', 'complete')),
    format INTEGER NOT NULL CHECK (format > 0)
);
CREATE TABLE page (
    stem TEXT PRIMARY KEY NOT NULL,
    tag TEXT NOT NULL UNIQUE,
    code TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    url TEXT NOT NULL,
    source TEXT NOT NULL,
    primary_msc TEXT NOT NULL
);
CREATE TABLE secondary_msc (
    page TEXT NOT NULL REFERENCES page(stem),
    code TEXT NOT NULL,
    position INTEGER NOT NULL CHECK (position > 0),
    PRIMARY KEY (page, code),
    UNIQUE (page, position)
);
CREATE INDEX secondary_code ON secondary_msc(code);
CREATE TABLE item (
    tag TEXT PRIMARY KEY NOT NULL,
    label TEXT NOT NULL UNIQUE,
    kind TEXT NOT NULL,
    title TEXT NOT NULL,
    title_from_source INTEGER NOT NULL CHECK (title_from_source IN (0, 1)),
    page TEXT REFERENCES page(stem),
    number TEXT,
    line INTEGER CHECK (line > 0),
    canonical_url TEXT NOT NULL,
    boundary INTEGER NOT NULL CHECK (boundary IN (0, 1)),
    proofs_in_sample INTEGER CHECK (proofs_in_sample >= 0),
    reading_position INTEGER NOT NULL UNIQUE CHECK (reading_position > 0),
    CHECK (boundary = (page IS NULL)),
    CHECK (boundary = (proofs_in_sample IS NULL))
);
CREATE INDEX item_page ON item(page);
CREATE TABLE proof (
    target TEXT NOT NULL REFERENCES item(tag),
    proof_index INTEGER NOT NULL CHECK (proof_index > 0),
    page TEXT NOT NULL REFERENCES page(stem),
    line INTEGER NOT NULL CHECK (line > 0),
    route INTEGER NOT NULL CHECK(route > 0),
    title TEXT NOT NULL CHECK(length(title) > 0),
    PRIMARY KEY (target, proof_index)
);
CREATE TABLE external_result (
    target TEXT NOT NULL REFERENCES item(tag),
    proof_index INTEGER NOT NULL CHECK(proof_index >= 0),
    proof_ref INTEGER GENERATED ALWAYS AS (nullif(proof_index, 0)) VIRTUAL,
    cite_key TEXT NOT NULL, locator TEXT NOT NULL,
    PRIMARY KEY (target, proof_index, cite_key, locator),
    FOREIGN KEY (target, proof_ref) REFERENCES proof(target, proof_index)
);
CREATE TABLE formal_link (
    target TEXT NOT NULL REFERENCES item(tag),
    link_index INTEGER NOT NULL CHECK(link_index > 0),
    source TEXT NOT NULL, match_kind TEXT NOT NULL, note TEXT NOT NULL, checked TEXT NOT NULL,
    PRIMARY KEY(target, link_index)
);
CREATE TABLE formal_declaration (
    target TEXT NOT NULL, link_index INTEGER NOT NULL,
    position INTEGER NOT NULL CHECK(position > 0), declaration TEXT NOT NULL,
    PRIMARY KEY(target, link_index, position),
    FOREIGN KEY(target, link_index) REFERENCES formal_link(target, link_index)
);
CREATE VIEW route_input AS
    SELECT DISTINCT p.target, p.route, e.prerequisite
    FROM proof p JOIN edge e ON e.consumer=p.target
    WHERE e.proof_index=0 OR e.proof_index=p.proof_index;
CREATE TABLE edge (
    prerequisite TEXT NOT NULL REFERENCES item(tag),
    consumer TEXT NOT NULL REFERENCES item(tag),
    role TEXT NOT NULL CHECK (role IN ('statement', 'proof')),
    proof_index INTEGER NOT NULL,
    -- Statement uses keep index 0. Only proof uses have a corresponding proof row.
    proof_ref INTEGER GENERATED ALWAYS AS (nullif(proof_index, 0)) VIRTUAL,
    PRIMARY KEY (prerequisite, consumer, role, proof_index),
    CHECK ((role = 'statement' AND proof_index = 0) OR (role = 'proof' AND proof_index > 0)),
    FOREIGN KEY (consumer, proof_ref) REFERENCES proof(target, proof_index)
);
CREATE INDEX consumer_idx ON edge(consumer, proof_ref);
CREATE VIEW dependency AS
    SELECT prerequisite, consumer, max(role = 'statement') AS in_statement,
           max(role = 'proof') AS in_proof
    FROM edge GROUP BY prerequisite, consumer;
"""


def _load(db, g):
    if g["format"] != 2:
        raise ValueError("Expected graph format 2")
    commit = g["commit"]
    db.execute("INSERT INTO build VALUES (?, ?, ?, ?, ?, ?)",
               (commit, "https://github.com/eulogica/modernmath/tree/" + commit,
                g["credit"], g["licence"], g["scope"], g["format"]))
    pages = g["pages"]

    def stem(i):
        if type(i) is not int or not 0 <= i < len(pages):
            raise ValueError(f"Unknown page index {i!r}")
        return pages[i]["stem"]

    for page in pages:
        db.execute("INSERT INTO page VALUES (:stem, :tag, :code, :title, :url, :source, :msc)", page)
        db.executemany("INSERT INTO secondary_msc VALUES (?, ?, ?)",
                       ((page["stem"], code, i) for i, code in enumerate(page["secondary"], 1)))

    nodes, order = g["nodes"], g["order"]
    if len(order) != len(nodes) or set(order) != set(nodes):
        raise ValueError("Reading order must contain each statement exactly once")
    for i, tag in enumerate(order, 1):
        n = nodes[tag]
        if tag != n["tag"]:
            raise ValueError(f"Inconsistent statement tag {tag}")
        boundary = n["page"] == -1
        db.execute("INSERT INTO item VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                   (tag, n["label"], n["kind"], n["name"], n["titleGiven"],
                    None if boundary else stem(n["page"]), n["num"], n.get("line"),
                    n["href"], boundary, n["proofCount"], i))
    db.executemany("INSERT INTO proof VALUES (?, ?, ?, ?, ?, ?)",
                   ((p["target"], p["index"], stem(p["page"]), p["line"], p["route"], p["title"])
                    for p in g["proofs"]))
    db.executemany("INSERT INTO external_result(target,proof_index,cite_key,locator) "
                   "VALUES (:target,:index,:key,:locator)", g["externalResults"])
    db.executemany("INSERT INTO formal_link VALUES (:target,:index,:source,:match,:note,:checked)",
                   g["formalLinks"])
    db.executemany("INSERT INTO formal_declaration VALUES (?, ?, ?, ?)",
                   ((r["target"], r["index"], i, d) for r in g["formalLinks"]
                    for i, d in enumerate(r["decls"], 1)))
    for u, v, roles in g["edges"]:
        for role in roles:
            if not re.fullmatch(r"S|P[1-9][0-9]*", role):
                raise ValueError(f"Invalid use {role!r} on {u} to {v}")
            db.execute("INSERT INTO edge (prerequisite, consumer, role, proof_index) VALUES (?, ?, ?, ?)",
                       (u, v, "statement" if role == "S" else "proof", 0 if role == "S" else int(role[1:])))


def _check(db, g):
    if db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
        raise ValueError("SQLite integrity check failed")
    if db.execute("PRAGMA foreign_key_check").fetchone():
        raise ValueError("Graph has dangling references")
    if db.execute("SELECT count(*) FROM dependency").fetchone()[0] != len(g["edges"]):
        raise ValueError("Expected one dependency for each distinct ordered pair")
    invalid = db.execute("""
        SELECT tag FROM item LEFT JOIN proof ON target = tag GROUP BY tag
        HAVING count(proof_index) != coalesce(proofs_in_sample, 0)
            OR max(proof_index) != count(proof_index)
        LIMIT 1
    """).fetchone()
    if db.execute("SELECT target FROM proof GROUP BY target HAVING max(route) <> count(DISTINCT route)").fetchone():
        raise ValueError("Invalid proof route numbering")
    if invalid:
        raise ValueError(f"Inconsistent proof count or numbering for {invalid[0]}")


def write_db(g, path):
    """Build and validate in the destination directory before replacing an earlier edition."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=path.parent) as tmp:
        staged = Path(tmp) / "graph.sqlite"
        with closing(sqlite3.connect(staged)) as db:
            db.executescript(SCHEMA)
            with db:
                _load(db, g)
                _check(db, g)
        staged.replace(path)
