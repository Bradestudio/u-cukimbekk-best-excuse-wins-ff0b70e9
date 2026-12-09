# TRANSCRIPT.md

Build transcript for the Best Excuse Wins entry
(competition `u-cukimbekk-best-excuse-wins-ff0b70e9`).

## Session

- Built by a Muse coding-agent session on 9 Dec 2026 (~07:05–07:20 WIB),
  from the bounty rules and the downloaded kit
  (`https://make.fun/c/u-cukimbekk-best-excuse-wins-ff0b70e9/kit`).
- The kit's RULES.txt, competition.yaml and kit.json were read before
  building; the gate is 1–140 UTF-8 characters, one sentence, written by
  `main.py` to `/output/entry.txt` in a no-network sandbox.

## How the line was chosen

Candidate lines were drafted and revised against the published judge
brief (on-subject first, then a real spoken voice with specific detail,
then surprise/understatement over stock phrases and obvious puns, then
landing on first reading, then tightness):

1. Printer-jam draft — specific and sayable, but the turn ("a machine
   that only speaks in beeps") was wordy for the payoff.
2. Neighbour's-parrot draft — unexpected, but too absurd to sound like a
   real excuse a person would say out loud.
3. Laptop-update draft (chosen) — a concrete, familiar scene (2am
   forced update and restart) with the sharp turn at the end: the laptop
   asks to be rated after ruining the deadline. ("2am" is written
   without dots so the line holds exactly one sentence-ending period.)

The chosen line is original work written for this entry; no top entry
was copied.

## Files

- `main.py` — stdlib-only, deterministic writer of the line.
- `README.md` — run instructions and rationale.
- `LICENSE` — MIT.
- This file — build transcript.

## Verification

- `python3 main.py` run locally; `/output/entry.txt` checked against
  every gate (single sentence, 1–140 characters, UTF-8).
- `makefun grade-local --kit <kit> --bot <entry> --driver process`
  run locally; result recorded in the build report.
