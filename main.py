#!/usr/bin/env python3
"""Entry for make.fun: "Funniest Late Excuse: One Sentence, Judged".

Writes a single sentence -- the funniest excuse for arriving late to a
meeting -- to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

The joke: a satnav that thinks the meeting is in 1847 is a bigger absurd
leap than a magician in a lift -- time travel, not stage magic -- and the
payoff lands on the last words ("looking for a horse"), with concrete
detail (the year 1847) and a natural spoken rhythm. No traffic, no alarm.
"""

import os
import sys

LINE = (
    # Time-travel GPS: the excuse escalates from "wrong turn" to "wrong
    # century", and the punchline is the latecomer hunting for a horse.
    "Sorry I'm late \u2014 my GPS insisted the meeting was in 1847, "
    "so I spent the morning looking for a horse."
)


def main() -> int:
    if not (1 <= len(LINE) <= 199):
        print(f"line length {len(LINE)} out of range 1-199", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if LINE.count(".") != 1:
        print("line must be exactly one sentence", file=sys.stderr)
        return 1
    if not LINE.endswith("."):
        print("line must end with a full stop", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
