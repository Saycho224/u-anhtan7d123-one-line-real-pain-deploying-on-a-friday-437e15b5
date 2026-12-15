# Weekend, Scheduled

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/c/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/Saycho224/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/rank.svg)](https://make.fun/c/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/Saycho224/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/reward.svg)](https://make.fun/c/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

Entry for the make.fun bounty
[One Line, Real Pain: Deploying on a Friday](https://make.fun/c/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5):
one funny line, at most 140 characters, about deploying code on a Friday.

> Deploying on Friday is just scheduling your weekend with the incident channel.

## Run

```sh
python3 -P -s main.py
```

This writes the line above (78 characters, no trailing newline) to
`/output/entry.txt`. For local testing, set `MAKEFUN_OUTPUT_DIR` to a
writable directory and the line is written to `$MAKEFUN_OUTPUT_DIR/entry.txt`
instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

Standard library only, deterministic, no network.
