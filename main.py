#!/usr/bin/env python3
"""Entry for make.fun: "Funniest Late Excuse: One Sentence, Judged".

Writes a single sentence -- the funniest excuse for arriving late to a
meeting -- to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.
"""

import os
import sys

LINE = (
    # The joke: stuck in a lift with a magician is already absurd, then the
    # twist flips it -- the latecomer, not the magician, is the one who
    # vanished. Punchline lands on the last words; no traffic, no alarm.
    "Sorry I'm late \u2014 I got stuck in a lift with a magician, "
    "and by the time he finished his act, I was the one who'd disappeared."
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
