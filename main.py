#!/usr/bin/env python3
"""The Microwave's Best Excuse.

A deadpan excuse from the microwave itself: the plate kept spinning,
the food came out cold, and the microwave explains why as if that
makes perfect sense — with one small twist at the end.

Prints exactly one line (<=280 chars), deterministic, stdlib only.
Writes nothing to the current working directory before printing.
"""

import os
import sys

LINE = (
    "I spun your plate for two minutes straight because rotation is my job, "
    "not heating — the microwaves took the day off, and your soup voted to stay cold."
)


def main():
    # Print first, before any file work, so stdout is never blocked
    # by the best-effort output-file write below.
    print(LINE, flush=True)
    # Best-effort copy of the same line for the harness. Any failure
    # here must never change the exit code or the stdout output.
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
