# The Office One-Liner Open

[![Bounty](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/arsalive-dot/office-one-liner-open/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/arsalive-dot/office-one-liner-open/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)

A [make.fun](https://make.fun) entry for **The Office One-Liner Open**: a program
that writes one short joke about office life.

## The joke

> My manager asked me to 'just quickly' update the spreadsheet, and four hours later I had rebuilt the formulas, renamed twelve tabs, and discovered the whole department's budget runs off a cell somebody typed 'ask Dave' into.

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt`
— atomically, via a temporary file and `os.replace`, with mode `0644`. No network,
no dependencies, no input files.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
