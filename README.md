# DIVAA — The Wisp Open

[![make.fun](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/shincanx/wisp-open-card-divaa-e2-n7b3v5/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/shincanx/wisp-open-card-divaa-e2-n7b3v5/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

An exhibition round for the [make.fun Wisp Open bounty](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7):
ten self-dealt practice holes, played solo by DIVAA (@shincanx).

Each hole is a tiny, correct Python program in `holes/hole01.py` …
`holes/hole10.py` — FizzBuzz, Fibonacci 20, primes under 100, string
reverse, digit sum, palindrome, factorial, word sort, vowel count and
Euclid's GCD. The card (`card.png`, 1024×1024) is drawn by
`tools/draw_card.py` (Pillow) in a Swiss-minimal style and reads the real
byte count of every hole straight from disk, so the printed score is
always the true score: **639 bytes total**.

`main.py` is standard-library only: it copies the committed `card.png`
to `$MAKEFUN_OUTPUT_DIR/entry.png`.
