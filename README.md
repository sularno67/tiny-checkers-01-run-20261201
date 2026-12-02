# Kingside

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sularno67/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sularno67/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine that fits in 4 KB of Python.

`main.py` is the whole engine (3,896 bytes): negamax with alpha-beta
pruning, iterative deepening to depth 7, a transposition table, capture
extensions (quiescence through forced jumps), and a fixed node cap of
16,000 nodes per depth so a move always finishes well inside the limit.
The search is fully deterministic — fixed depths and node counts, never
a clock, never randomness.

Evaluation, from the side to move: material (man 100, king 132),
advancement toward crowning, central-square bonuses, back-rank guard,
mobility (empty diagonals), and a king-centralisation term in sparse
endgames. Move ordering is capture-first (most pieces taken first),
then most advancing quiet moves, with the transposition-table move
tried first.

The engine plays both colours through the env protocol (`POST /game`,
`POST /move`), generates its own legal moves (compulsory captures,
multi-jumps with the same piece, crowning ends the move), and uses the
env's `legal_moves` only to pick the root move.

Standard library only. No other file is read, imported or executed.
