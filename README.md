# Tiny Checkers

A strong checkers engine in 4 KB of Python (stdlib only).

`main.py` talks to the match environment over HTTP (`MAKEFUN_ENV_URL`):
`POST /game` to get the game in play, `POST /move` to play a move,
`POST /resign` to resign. OpenSpiel checkers rules: compulsory captures,
multi-jumps, crowning ends the move, 40-ply no-capture draw, 400-ply draw.

Engine: bitboards, alpha-beta with iterative deepening to a fixed node
budget (15,000 nodes/move, fully deterministic — no clock, no randomness),
transposition table, killer + history move ordering, quiescence through
forced captures, material + piece-square + trade evaluation.

Practice trial-0 (kit): Elo 1184 (5W / 13D / 6L over 24 games) — above the
house depth-7 baseline (~1160), near depth-8 (1235). Typical move ~0.17 s,
max ~0.65 s, well inside the 10 s/move limit.

Run: `MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py`
