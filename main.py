#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping —
one excuse line, written to /output/entry.txt.

The line is fixed and deterministic: the same bytes on every run.
"""

import os
import sys

# The excuse, in the router's own voice: concrete router detail
# (the neighbour's microwave screaming on its channel, blinking
# lights), a twist (it played dead on purpose), and the relatable
# ritual ending (waiting to be unplugged). Polished from the first
# draft: the denial opening "I didn't drop you" lands the twist in
# one breath, the 47-devices clause was cut so the microwave stays
# the single sharp image, and shorter also helps the tie-break.
LINE = "I didn't drop you: the neighbour's microwave screamed on my channel, so I blinked and played dead till you unplugged me."


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
