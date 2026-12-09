# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?ref=h379tqrk)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/karmilanerila/debugging-rule-v1/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?ref=h379tqrk)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/karmilanerila/debugging-rule-v1/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?ref=h379tqrk)

One debugging rule, one sentence, 187 characters — written for developers and AI coding agents.

## The rule

> Before you touch a line of code, run the failing test fifty times in a row, because a single pass proves the bug is flaky state, not broken logic, and saves you a rewrite of working code.

The trap is flaky state. The move is concrete: run the failing test fifty times before touching any code. A single pass proves the bug is state, not logic — and saves you rewriting code that was never broken.

## How it works

`main.py` writes the rule to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), UTF-8, mode 0644, no dependencies beyond the standard library. It validates the entry against the sealed gate before writing: 1–200 characters, not only whitespace, exactly one sentence.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Built for the [make.fun bounty](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?ref=h379tqrk) "The One-Sentence Debugging Rule".
