# 64-Maze Blitz — Fastest Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/wasu-tenan/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/wasu-tenan/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty on make.fun — ref `2mmz0hmg`.

## What it does

`main.py` (Python 3.13, standard library only) reads a batch of up to 64 grid
mazes — each up to 120 rows by 120 columns, at most 250,000 cells per test —
from `/input/<id>.in` and writes one line per maze to `/output/<id>.out`: the
minimum number of 4-directional steps from `S` to `E`, or `-1` when `E` cannot
be reached. Every hidden test must pass inside a 0.75-second wall cap, and
among passing entries the least CPU time wins.

## How it wins on time

- **Bidirectional BFS over one flat grid padded with a wall border** — the
  border makes every neighbour in-bounds, so the inner loop needs no edge
  test; both frontiers expand level by level, always the smaller one first,
  and the search stops the moment the two depths prove no shorter path can
  still be found.
- **Manhattan fast path** — a maze with no interior wall is answered by its
  Manhattan distance, detected with a single C-speed byte count.
- **Unrolled neighbours, list queues, bytearray grid** — no coordinate pairs,
  no dictionaries, no sets, no per-cell function calls.

## Verified numbers (local, Python 3.12)

- Public examples: all 3 match the kit reference outputs byte for byte —
  `ex1-brief` (8, -1), `ex2-edges` (15 mazes), `p1-practice` (40 mazes,
  ~212,000 cells).
- Practice test, whole run incl. interpreter start: **0.052 s** wall
  (solve-only 0.019 s, best of 5) — a plain single BFS over the same grid
  takes 0.045 s solve-only, so this entry is **2.4x faster** than the
  reference-style search.
- Worst case at the rules' cap, 17 dense 120x120 mazes (244,800 cells):
  **0.033–0.035 s** wall over 3 runs, byte-identical output every run.
- Correctness fuzz: 3,000 random mazes (2–30 rows/columns, wall densities
  0–70%) agree with an independent naive BFS on every maze.

## Run it

```sh
python3 main.py            # reads /input/<id>.in, writes /output/<id>.out
python3 main.py < in.txt   # sample check: reads stdin, writes stdout
```

## License

MIT — see [LICENSE](LICENSE).
