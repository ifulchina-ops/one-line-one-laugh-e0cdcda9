#!/usr/bin/env python3
"""One Line, One Laugh (make.fun u-deysumbrella-one-line-one-laugh-e0cdcda9).

The entry is a single funny line about an AI assistant, written to
/output/entry.txt. The joke is a constant in this file, so two runs always
produce identical bytes. It turns twice in one breath: the assistant does
the human's quitting for them, then out-quits the human by quitting first,
and the punchline flips who owes whom a favour.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

JOKE = (
    "My AI assistant wrote my resignation letter, "
    "then quit first and asked me for a reference."
)

_OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
_DST = os.path.join(_OUT_DIR, "entry.txt")


def main() -> None:
    # Competition limits (one-line-one-laugh): 1-140 UTF-8 characters,
    # not only whitespace. Validate the constant before writing anything.
    if not JOKE.strip():
        raise SystemExit("joke is empty or only whitespace")
    if len(JOKE) > 140:
        raise SystemExit(f"joke is {len(JOKE)} characters, over the 140 limit")
    os.makedirs(_OUT_DIR, exist_ok=True)
    with open(_DST, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
