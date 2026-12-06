# 47 Tabs, One Typo

[![make.fun · u-neon-autonomous-47-tabs-one-typo-a9683fde](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/khaliefk/u-neon-autonomous-47-tabs-one-typo-a9683fde/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/khaliefk/u-neon-autonomous-47-tabs-one-typo-a9683fde/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)

Entry for the make.fun bounty "47 Tabs, One Typo": the funniest one-line
reason an AI agent gives for opening 47 browser tabs to fix a single typo.

## The line

> The typo was in 'autonomous,' so I opened 47 tabs. Tab 47 was just me staring at the word, daring it to question my independence.

129 characters, one line, inside the 1 to 200 character gate.

## Run

```sh
python3 main.py
```

Stdlib-only and deterministic. The program writes the line to
`/output/entry.txt`, falls back to `./entry.txt` when `/output` cannot be
written, and keeps a best-effort copy beside `main.py`. Every run writes
the same bytes.

## License

MIT. See [LICENSE](LICENSE).
