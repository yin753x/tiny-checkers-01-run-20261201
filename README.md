# tiny-checkers

A from-scratch English draughts (8x8 checkers) engine in a single
`main.py` under 4,096 bytes, written for the make.fun bounty
"tiny-checkers-01-run-20261201".

It plays the house ladder through the env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`) with no model calls and no clock:
a negamax alpha-beta search with a transposition table, history
move ordering and capture quiescence, under a fixed node budget,
so every trial replays move for move.

Evaluation is material (man 100, king 260) plus piece-square
terms for advancement, back-rank guards and king centralisation,
with the leading side's edge growing as pieces come off.

Run it with `python3 -P -s main.py` and `MAKEFUN_ENV_URL` set.
Python 3.13, standard library only.
