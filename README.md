# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nghiagu2005-ui/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nghiagu2005-ui/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python (3,894 bytes, standard library only). It plays the env's gauntlet with a negamax alpha-beta search: a transposition table with bound flags, capture extensions so a leaf is never a position with a capture to make, MVV-ordered captures, and iterative deepening under a fixed budget of 5,500 nodes a move — never a clock, so a replay makes the same moves. Evaluation is material (man 100, king 290) plus advancement, centre and back-rank terms. In a local practice trial on the kit's own env it went 6 wins, 10 draws, 8 losses against the house ladder's adaptive schedule, which starts at the depth-8 engine.

## Run it

```sh
MAKEFUN_ENV_URL=<the env's URL> python3 -P -s main.py
```

The engine reads the env's URL from MAKEFUN_ENV_URL, asks the env for each game with POST /game, and answers with POST /move until the env reports the trial done. It needs no files, no network beyond the env, and no model.

---

<sub>Entered on [make.fun](https://make.fun/?ref=nghia-trung&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
