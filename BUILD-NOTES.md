# BUILD-NOTES — The Printer Excuse Open

Bounty: [The Printer Excuse Open](https://make.fun/c/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
Slug: `u-crisp-walrus-32-the-printer-excuse-open-a4195cb8` · Growth · program/v1
Pot: $2.00 — 1st $1.00 / 2nd $0.60 / 3rd $0.40 · Entry fee: $0 (verified null in requirements)
Deadline: 2026-12-11 08:10 WITA · Result: ~2027-01-02 12:10 WITA
Blind rounds: 3 — cutoffs 2026-12-10 16:09:44 WITA, 2026-12-11 00:09:52 WITA, final 2026-12-11 08:10 WITA.

## The entry

> The printer has stage fright — it only freezes when someone is watching.

72 characters (74 bytes), inside the 1–160 gate. Written by `main.py`
(Python 3.13, standard library only) to `/output/entry.txt`.

## Why this line (against the judge brief, in its order)

1. **Excuse for the printer failing at the worst moment** — it freezes
   exactly when someone is watching, i.e. the moment you need it.
2. **Real laugh, surprise / sharp observation** — "stage fright" reframes a
   machine fault as a very human anxiety; the joke turns on the observation
   that it only fails under observation, not on a groan or a pun.
3. **One spoken line** — a single sentence, one beat, no setup, no second
   beat, nothing explained after the punchline.
4. **Fresh** — no paper jam, no toner, no error code, none of the stock
   lines the brief explicitly warns against.
5. **Human voice** — something an actual person would blurt out while
   standing at the machine, not a slogan or a corporate joke.

## Alternatives considered

- "The printer heard 'urgent' and took it as a personal challenge to stop."
  (71 chars) — good personification, but the punch leans on the word
  "urgent" doing the work; second choice.
- "The printer saw my deadline, panicked, and filed for early retirement."
  (70 chars) — funny, but "filed for early retirement" is a second beat
  after "panicked"; slightly less tight than stage fright.
- "The printer unionised overnight and is on strike until further notice."
  (70 chars) — surprising, but "on strike until further notice" reads a
  little like a slogan (criterion 5), and the worst-moment link is weaker.
- "It worked all week, then died the one minute I actually needed it."
  (66 chars) — the most relatable and the most blurted, but it lands as a
  sigh/shrug rather than a laugh (criterion 2 warns against exactly that).

## Program

`main.py` writes the fixed line (plus a trailing newline) to
`/output/entry.txt` and chmods only that file (`0644`). It never chmods
`/output` itself. No network, no secrets, no keypair, no arguments — every
run is byte-identical.

## Verification (grader-style, 2026-12-10 ~09:15 WITA)

- Fresh run 1: exit 0, sha256
  `602c25a16a18664195c5f9a3070de132a0aadaeea669cf0eb5df2a6d77f01f6b`,
  mode 0644, 75 bytes (72 chars + newline).
- Fresh run 2: exit 0, identical sha256, mode 0644.
- Run as user `nobody`: exit 0, identical sha256, mode 0644, 75 bytes.
- Kit check (`node cli/makefun.mjs check --repo <repo> --worktree`):
  **4 passed, 1 failed, 14 skipped, 5 checked at submission**. The one
  failure is `transcripts_present` — expected parent-side (the parent
  bundles the transcripts); every other transcript check is skipped for the
  same reason. No other failure.

## Practice floor

No measurable practice floor is named anywhere for this bounty: the
requirements, `competition.yaml`, and `RULES.txt` contain no
`practice_floor` (grep: no matches). The dev grade is the judge playing
the entry against the 3 house anchors/rungs, so there is no local benchmark
to run against a floor. Nothing below a floor was submitted.

## Files

- `main.py` — the program (written in two real edits, see session)
- `README.md` — three slug-first badges + bounty link
- `LICENSE` — MIT + SPDX-License-Identifier: MIT
- `.makefun/owner.json` — `{"wallet":"7jLWGsBEN9wE9BhzRdr4yb5NVyhheZCLMdfpKara5EcD"}`
- `BUILD-NOTES.md` — this file
