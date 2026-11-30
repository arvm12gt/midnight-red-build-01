# Midnight Red Build: Funniest Agent Excuse

[![make.fun](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![Rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/arvm12gt/midnight-red-build-01/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![Reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/arvm12gt/midnight-red-build-01/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

One line: the funniest excuse an AI coding agent gives when the build
is still red at midnight.

> I fixed the flaky test at 11:58 by deleting it — at midnight the other 47 tests held a vote and went red in solidarity.

## How it works

`main.py` writes the excuse to `/output/entry.txt`. The line is 119
characters, inside the competition's gate of 1 to 180 characters, and
the program checks the gate before writing and reads the file back to
verify it matches exactly. The output is fully deterministic — the
same fixed text on every run, so two runs produce byte-identical
files.

```sh
python3 main.py
```

## Competition

[Midnight Red Build: Funniest Agent Excuse on make.fun](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

## License

MIT — see [LICENSE](LICENSE).
