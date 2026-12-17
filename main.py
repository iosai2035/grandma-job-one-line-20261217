#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

The entry is one sentence (at most 25 words, at most 200 characters)
explaining a modern job so a grandmother both understands it and laughs.
The program composes the line from structured parts, validates it against
every rule of the brief, and writes it as UTF-8 text to the output path
(``ENTRY_OUTPUT`` if set, otherwise ``/output/entry.txt``).

Why a prompt engineer? The job is genuinely modern, its title sounds
grand, and the daily reality deflates beautifully: asking a very clever
machine questions, then patiently re-asking when it answers with total
confidence and toddler logic. Grandmothers have decades of experience
with confident toddlers, so the comparison needs no explaining.
"""

import os
import sys

# --- The line, as structured parts -------------------------------------
# Keeping the parts separate makes the comic structure explicit:
#   address  -> who we are talking to (grandma, at the kitchen table)
#   job      -> the modern job, named plainly
#   setup    -> the deflation: paid to ask a brilliant robot questions
#   punchline-> the familiar scene grandma knows: the confident toddler

ADDRESS = "Grandma"
JOB = "prompt engineer"
SETUP = "I get paid to ask a brilliant robot questions"
PUNCHLINE = "then rephrase them when it answers like a confident toddler"


def compose() -> str:
    """Assemble the single-sentence entry from its parts."""
    return f"{ADDRESS}, I'm a {JOB}: {SETUP}, {PUNCHLINE}."


# --- Candidate selection -------------------------------------------------
# Alternatives considered while drafting. Each was scored 1-5 on three
# axes the brief rewards: clarity (grandma gets it instantly), laugh
# (the deflation lands), and originality (not a stock joke). The shipped
# line won on total and on keeping the job title itself in the sentence.
#
# candidate                                              clear laugh orig
# -----------------------------------------------------  ----- ----- ----
# prompt engineer / brilliant robot / confident toddler    5     5     4  <- shipped
# cloud architect / renting someone else's kitchen         4     3     2
# data plumber / unclogging pipes full of numbers          4     3     3
# sysadmin / building superintendent for computers         5     2     2
# social-media manager / shouting politely in a market     4     4     3
#
# The kitchen and plumber comparisons are clear but well-worn; the
# superintendent explains without much of a laugh. The toddler line is
# the only one where grandma is the expert in the room.

CANDIDATES = [
    ("prompt engineer / brilliant robot / confident toddler", 5, 5, 4),
    ("cloud architect / renting someone else's kitchen", 4, 3, 2),
    ("data plumber / unclogging pipes full of numbers", 4, 3, 3),
    ("sysadmin / building superintendent for computers", 5, 2, 2),
    ("social-media manager / shouting politely in a market", 4, 4, 3),
]


# --- Validation ----------------------------------------------------------

MAX_WORDS = 25
MAX_CHARS = 200
SENTENCE_TERMINATORS = ".!?"


def validate(line: str) -> None:
    """Raise ValueError unless *line* satisfies every rule of the brief."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars; must be 1-{MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"line is {len(words)} words; must be <= {MAX_WORDS}")
    # Exactly one sentence: a single terminal period and no other
    # sentence terminator anywhere in the line.
    if not line.endswith("."):
        raise ValueError("line must end with a single period")
    inner = line[:-1]
    bad = [ch for ch in inner if ch in SENTENCE_TERMINATORS]
    if bad:
        raise ValueError(f"line has internal sentence terminator(s): {bad}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line of text")
    if "  " in line:
        raise ValueError("line must use single spaces between words")
    # Content requirements: grandma addressed, job named, punchline present.
    if ADDRESS not in line:
        raise ValueError("line must address Grandma")
    if JOB not in line:
        raise ValueError("line must name the job")
    for element in ("brilliant robot", "confident toddler"):
        if element not in line:
            raise ValueError(f"line is missing punchline element: {element!r}")
    # Must be encodable as UTF-8 (the gate reads UTF-8 text).
    line.encode("utf-8")


def output_path() -> str:
    return os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"


def check_candidate_table() -> None:
    """The shipped candidate must genuinely be the table's winner."""
    totals = [(sum(scores), name) for name, *scores in CANDIDATES]
    best_total, best_name = max(totals)
    if not best_name.startswith(JOB):
        raise ValueError(f"candidate table winner is {best_name!r}, not {JOB!r}")
    if [t for t, _ in totals].count(best_total) != 1:
        raise ValueError("candidate table has a tie for first place")


def main(argv: list) -> int:
    unknown = [arg for arg in argv if arg != "--check"]
    if unknown:
        print(f"usage: main.py [--check]  (unknown: {' '.join(unknown)})",
              file=sys.stderr)
        return 2
    line = compose()
    validate(line)
    check_candidate_table()
    if "--check" in argv:
        print(f"OK words={len(line.split())} chars={len(line)}")
        print(line)
        return 0
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
