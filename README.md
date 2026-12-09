# Lift Tertahan Ember Koi

![make.fun](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)

Entry for the make.fun bounty
[Late Again: The One-Line Excuse](https://make.fun/c/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef).

`main.py` writes one believable but funny excuse sentence
(1-140 characters, single terminating period) to
`entry.txt` in the output directory.

## Run

```sh
python3 main.py
# writes /output/entry.txt by default

OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt
```

The output is deterministic: repeated runs produce
byte-identical `entry.txt` files.
