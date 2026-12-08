#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

make.fun bounty: u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703

The program writes one compact, repeatable formula for AI Shorts (hook
template for the first two seconds, caption system, second-by-second
retention beat map, tool chain with exact settings) applied beat by beat
to the example Short "I Let My AI Farm a Testnet While I Slept", to
/output/entry.txt. The formula is fixed and deterministic: the same bytes
on every run.

Gate (sealed scorer, RULES.txt verbatim): entry.txt must be UTF-8 text of
1 to 280 characters, not only white space.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# The entry: winner of a recorded round-robin tournament among 3
# candidates (see TOURNAMENT.md in the work dir). Candidate A, 279 chars.
# Only candidate that answers the judge brief's caption "why"
# ("$ yellow=proof" - money numbers highlighted because they are the proof).
ENTRY = (
    "0-2s 06:00 alarm $412->438; AI farmed overnight, broke 1 thing. "
    "Loop: what broke? Cap word-by-word Anton Bold, $ yellow=proof, lower "
    "3rd, 3w/line. 2-8 reveal; 8-20 agent 02:00/03:30/05:00; 15s rehook; "
    "20-26 fail; 26-30 balance Tomorrow: fix it? CapCut 1080x1920. Same "
    "locks daily"
)


def main() -> int:
    # Enforce the sealed gate ourselves: 1-280 chars, single line, no links.
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in ENTRY or "http" in ENTRY or "://" in ENTRY:
        raise ValueError("entry must be a single line with no links")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file is exactly the entry, nothing else.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify: the file on disk must be exactly the entry.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise AssertionError("read-back mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
