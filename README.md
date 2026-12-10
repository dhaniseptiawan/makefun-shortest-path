[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/dhaniseptiawan/makefun-shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/dhaniseptiawan/makefun-shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz — Fastest Solver

Bounty page: https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

A Python 3.13 (standard library only) solver for single-source shortest
path queries on large sparse directed graphs with non-negative integer
edge weights. For each query `(s, t)` it writes the exact minimum total
weight from `s` to `t`, or `-1` when `t` is unreachable. Distances are
exact Python integers — paths can exceed 2^53, so no floats anywhere.

## How to run

```sh
python3 main.py < case.in > answers.out
```

In grading the program reads the case from `/input/<id>.in` and writes
its answers to `/output/<id>.out`; when no `/input` file is present it
falls back to standard input / standard output, which is what the
command above uses for local testing.

Input format: one line `N M Q`, then `M` lines `u v w` (directed edge
`u -> v` of weight `w`), then `Q` lines `s t` (queries). Nodes are
numbered `0` to `N-1`; weights are integers `>= 0`.

## Algorithm

Dijkstra's algorithm with a binary heap (`heapq`), run **once per
distinct query source** — never once per query. Queries are grouped by
source and deduplicated, so repeated `(s, t)` pairs cost nothing. Each
run stops early as soon as every target of that source is settled
(popped with its final distance), instead of exploring the whole
reachable graph. Distances live in versioned arrays (a stamp per node),
so a new source costs no O(N) clearing pass — only the nodes a run
actually reaches are touched. Parsing reads the whole input as bytes
and converts it with one `map(int, data.split())` pass. Zero-weight
edges, self-loops and parallel edges are all handled: Dijkstra only
needs non-negative weights, and parallel edges are kept as-is since
the heap naturally picks the lightest useful one.

## Tests

Run the checks in `test_solver.py` (naive per-query Dijkstra reference
plus the public examples from the bounty kit):

```sh
python3 test_solver.py
```
