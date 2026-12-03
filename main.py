#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short seven-day desk-break plan for office workers to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: ./out/entry.txt).
One routine per day, five minutes or less, no equipment. Deterministic,
stdlib only, no network, no arguments.
"""

import os
import sys

ENTRY_TEXT = """Seven-Day Desk-Break Plan — 5 min/day, no equipment. Move gently, never force a stretch; stop if it hurts.
Day 1 Mon 10:00 Neck: chin tucks x8 (3s hold), ear-to-shoulder 15s each side, gaze far away 20s, 3 slow breaths.
Day 2 Tue 10:00 Shoulders: rolls x10 each way, shoulder-blade squeezes x8 (3s), arm circles x8, gaze far 20s, 3 breaths.
Day 3 Wed 11:00 Back: seated twist 20s each side, arch and round your back x6, tall sit, chin back 5s x5, eyes shut 20s, 3 breaths.
Day 4 Thu 15:00 Eyes & wrists: gaze 20 ft away 20s, slow blinks x10, wrist circles x10, wrist stretch 15s each, 3 breaths.
Day 5 Fri 10:00 Legs: seated march x10 each leg, ankle circles x10, chair-supported calf raises x10, tall sit, 3 breaths.
Day 6 Sat 11:00 Reset: neck stretch 15s each side, shoulder rolls x10, seated twist 20s each side, gaze far 20s, 3 breaths.
Day 7 Sun 11:00 Breathe: 5 slow breaths, gentle neck rolls x5 each way, shoulder rolls x10, gaze far 20s, keep your best two moves daily."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
