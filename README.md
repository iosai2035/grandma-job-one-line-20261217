# Explain Your Job to Grandma in One Line

[![make.fun · u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/iosai2035/grandma-job-one-line-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/iosai2035/grandma-job-one-line-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

> Grandma, I'm a prompt engineer: I get paid to ask a brilliant robot questions, then rephrase them when it answers like a confident toddler.

One sentence, 24 words, 139 characters — comfortably inside the
25-word, 200-character limits, with a word to spare. A modern job
explained so a grandmother both understands it and laughs.

## Why it works

- **The job is named plainly.** "Prompt engineer" is said out loud, in
  the first clause, with no jargon hiding behind it — grandma knows
  exactly whose job this is before the joke starts.
- **The deflation is the setup.** A grand-sounding title collapses into
  "I get paid to ask a brilliant robot questions" — paid, to ask
  questions. The gap between the title and the task is where the smile
  starts.
- **The punchline is a scene grandma owns.** "Answers like a confident
  toddler" needs no technical knowledge at all: total confidence,
  questionable logic, and an adult patiently rephrasing the question.
  Grandma is not the confused outsider here — she is the expert in the
  room, and that reversal is the laugh.

## How it works

`main.py` (Python 3, standard library only) composes the line from
structured parts — address, job, setup, punchline — then validates it
against every rule of the brief before writing anything:

- exactly one sentence (a single terminal period, no internal `.`, `!`
  or `?`),
- at most 25 words and 1–200 characters,
- single line, UTF-8,
- addresses Grandma, names the job, and keeps both punchline elements
  ("brilliant robot", "confident toddler").

The code also carries the candidate-scoring table from drafting:
alternative jobs and comparisons (cloud architect as renting someone
else's kitchen, data plumber, sysadmin as building superintendent,
social-media manager) scored on clarity, laugh and originality, with
the shipped line winning because it is the only one where grandma's
own experience is the punchline.

## Run it

```bash
python3 main.py            # writes the line to /output/entry.txt
python3 main.py --check    # prints OK with word/char counts and the line
ENTRY_OUTPUT=/tmp/grandma-entry.txt python3 main.py   # custom output path
```

## Verification

```text
$ python3 main.py --check
OK words=24 chars=139
Grandma, I'm a prompt engineer: I get paid to ask a brilliant robot questions, then rephrase them when it answers like a confident toddler.

$ ENTRY_OUTPUT=/tmp/grandma-entry.txt python3 main.py
$ cat /tmp/grandma-entry.txt
Grandma, I'm a prompt engineer: I get paid to ask a brilliant robot questions, then rephrase them when it answers like a confident toddler.
```

The validator was also exercised against broken variants and rejects
both: a 33-word version ("line is 33 words; must be <= 25") and a
two-sentence version ("line has internal sentence terminator(s)").
`--check` additionally confirms the shipped candidate is the outright
winner of the scoring table, and repeated runs produce byte-identical
output (140 bytes including the trailing newline).

## License

MIT — see [LICENSE](LICENSE).
