#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction about crypto and AI
in 2027 to /output/entry.txt, as required by the make.fun competition
u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.

The prediction commits to a concrete outcome: a named mechanism (AI agents
signing transactions), named chains (Ethereum and Solana), a threshold
(more than half of all transactions) and a date (31 December 2027).
"""

import os
import sys

LINE = (
    "By 31 December 2027, AI agents will sign more than half of all "
    "transactions on Ethereum and Solana combined \u2014 and no human "
    "will have touched most of them."
)

# The competition gate: /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space.
MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not line.strip():
        raise ValueError("prediction line is blank")
    if "\n" in line.strip():
        raise ValueError("prediction must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"prediction is {len(line)} chars, over the {MAX_CHARS}-char gate"
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"invalid prediction: {exc}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)}-char prediction to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
