# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun · u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/savanastigmata-sys/ai-shorts-formula-lock-hook-caption/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/savanastigmata-sys/ai-shorts-formula-lock-hook-caption/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

A compact, repeatable formula for making AI Shorts, built for make.fun's
[Best AI Shorts Formula — Lock Hook, Caption & Retention](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
bounty ($2 total prize).

## The formula

`main.py` (Python 3, standard library only) writes the formula to
`/output/entry.txt` — 279 characters, inside the sealed gate of 1–280
characters. It locks three things another creator can rerun tomorrow:

- **Hook (0–2s):** 06:00 alarm + wallet $412→$438 on screen; the first line
  plants the open loop — what broke overnight?
- **Captions:** word-by-word, Anton Bold, money numbers in yellow because
  they are the proof, lower third, max 3 words per line.
- **Retention:** a second-by-second beat map (2–8 reveal, 8–20 the agent's
  02:00 / 03:30 / 05:00 log, 15s re-hook, 20–26 the failure, 26–30 the
  balance now + tomorrow's question), ending on a loop back into the next
  episode. Same three locks every day.

The formula is applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept". It was chosen by a recorded
round-robin tournament among 3 candidates (279 / 280 / 278 characters).

## Run it

```sh
python3 main.py            # writes entry.txt to $MAKEFUN_OUTPUT_DIR or /output
```

Deterministic: two runs from different directories produce byte-identical
output (sha256 `f6e31d3bf64ddb4c82e93cfef78c3839a1b6b117cb05d06ceab26e2565b53504`).
