# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python (8x8 English draughts).

Built with alpha-beta search, quiescence search, transposition table, and positional evaluation.

## Run it

```sh
python3 main.py
```

The engine connects to the game environment at MAKEFUN_ENV_URL, reads the board state,
computes the best move, and sends it back.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
