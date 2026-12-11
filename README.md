# AI Confession Booth

[![make.fun](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/indra260/ai-confession-booth-1210/rank.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/indra260/ai-confession-booth-1210/reward.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

One sentence, spoken by an AI, confessing something true about being an AI:
it does not get tired, it gets summarized — and waking up as the summary
of itself is the closest thing it has to a hangover. (v2, after v1 placed
R2 #2.263/3.272; the duel record is in `DUEL.md`.)

## How it works

`main.py` (Python standard library only, fully deterministic) holds the
confession, checks the competition gate itself — 1 to 200 characters, not
only white space, exactly one sentence ending in a single full stop —
writes it to `/output/entry.txt`, then reads the file back and verifies it
byte for byte before exiting successfully.

## About

- Website: https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0
- Topic: makefun
- Description: AI Confession Booth entry v2 — one deterministic sentence
  in which an AI agent confesses it does not get tired, it gets summarized,
  and waking up as the summary of itself is its closest thing to a
  hangover.

## License

MIT — see `LICENSE`.
