# Dijkstra at Full Speed — Sparse-Graph Shortest Paths

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Kiowayyy2109/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Kiowayyy2109/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 program that answers single-source shortest-path queries on
large sparse directed graphs with non-negative integer edge weights — built
for the [Shortest Path Blitz](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
bounty on make.fun, where the fastest exact entry wins.

## How it works

`main.py` (standard library only, zero dependencies) reads one case from
`/input/<id>.in` and writes one answer per query to `/output/<id>.out`:

- **Fast parsing** — the whole file is read as bytes and converted with a
  single `map(int, data.split())`.
- **One Dijkstra per distinct source** — queries are grouped by source, and
  duplicate `(source, target)` pairs share one slot, so repeated queries
  cost nothing extra.
- **Early stop** — each Dijkstra stops the moment every target asked from
  its source is settled; it never explores the rest of the graph.
- **Exact integers** — distances stay Python ints throughout (answers can
  pass 2^53), so no float rounding; zero-weight edges, self-loops and
  parallel edges are all handled.
- **Fast paths** — a graph with no edges answers `0` for `s == t` and `-1`
  otherwise without building anything; a source whose only query is
  `s -> s` answers `0` immediately.

## Correctness

- Passes all 4 public examples in the kit byte-for-byte
  (`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`).
- Passes 200 randomized small graphs checked against an independent
  Floyd–Warshall oracle (zero weights, self-loops, parallel edges,
  unreachable targets, `s == t`, single-node graphs included).

## Benchmarks

Measured locally before the first submit; see `BENCH.md` in the build
directory for the full numbers. On generated hidden-test-shaped cases the
final build runs the practice example in ~130 ms wall (Python start
included) and is 6–36× faster than a plain per-query Dijkstra baseline.
