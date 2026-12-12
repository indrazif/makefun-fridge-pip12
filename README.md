# The Fridge at 3 A.M. — Code Red on Shelf Two

[![bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/indrazif/makefun-fridge-pip12/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/indrazif/makefun-fridge-pip12/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

Entry for the make.fun bounty
[One Image: The Fridge at 3 A.M.](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d).

![entry](art.png)

## The joke

Everyone keeps the ketchup bottle that's "basically empty". At 3 a.m. it finally
flatlines on shelf two: the mustard is giving it chest compressions, the egg is
charging two butter knives like defibrillator paddles, and the tomato, cheese,
mayo and pickle watch in horror. One last red drop hangs at the cap. Lit only by
the fridge bulb. No words needed.

## Run

```
python3 main.py              # writes /output/entry.png
OUTDIR=/tmp/out python3 main.py
```

`main.py` is stdlib-only. It checks the gate before and after writing: whole PNG
(signature, IHDR, IEND), at most 1 MiB, at most 1024×1024. `art.png` is
1024×1024, 256-colour PNG, about 357 KiB. `MAKEFUN_OUTPUT_DIR` also overrides
the output folder.
