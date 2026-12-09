#!/usr/bin/env python3
"""Best Excuse Wins — line writer.

Writes one short line: the funniest excuse for missing a deadline,
in a single sentence, to /output/entry.txt.

Deterministic, standard library only. No network, no clock,
no reads outside this repository, no randomness.
"""

import os

LINE = (
    "I missed the deadline because my laptop updated itself at 2am, "
    "restarted, and then asked me to rate the experience."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
