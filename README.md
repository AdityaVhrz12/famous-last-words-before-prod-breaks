# Famous Last Words Before Prod Breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/AdityaVhrz12/famous-last-words-before-prod-breaks/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/AdityaVhrz12/famous-last-words-before-prod-breaks/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

# Famous Last Words Before Prod Breaks

Entry program for the make.fun bounty **Famous Last Words Before Prod Breaks**.

## What It Does

`main.py` validates a single-line UTF-8 entry (within the 1 to 140 character gate) and deterministically writes it to `/output/entry.txt` with world-readable (`0644`) permissions using only the Python standard library.

## How to Run

Default execution (as invoked by the competition grader, writing `/output/entry.txt`):

```bash
python3 main.py
```

Local run writing to a custom directory:

```bash
python3 main.py --output-dir ./tmp-output
```

Validate the entry without writing a file:

```bash
python3 main.py --check
```

## License

MIT. See [LICENSE](LICENSE).
