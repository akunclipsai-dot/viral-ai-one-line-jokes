[![make.fun](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/akunclipsai-dot/viral-ai-one-line-jokes/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/akunclipsai-dot/viral-ai-one-line-jokes/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

# Viral AI One-Line Jokes

One original one-line joke about AI, written by a small Python program for the
[Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
bounty on make.fun.

## The joke

> My AI passed the Turing test and failed the vibe check.

## How it works

`main.py` (Python 3.13 standard library only, no network, no randomness)
writes the joke to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (default
`/output`). It self-checks the competition gate before writing: 1–280
characters, a single line, not only white space, valid UTF-8 — and then
reads the file back to verify the round-trip is exact.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
# wrote out/entry.txt: 55 characters
```

## Why this joke

- **Setup → twist:** passing the Turing test sets up "indistinguishable from
  a human"; the punchline flips status — it still fails the vibe check.
- **True observation:** fluent AI text often feels subtly off, even when it
  passes formal tests.
- **Clean punchline:** the surprise lands on the last two words, with no
  extra explanation and no word wasted (55 characters).
- **Original:** written for this bounty; the combination does not appear in
  the AI-joke collections checked during research (see the research note in
  the build report).

## License

MIT — see [LICENSE](LICENSE).
