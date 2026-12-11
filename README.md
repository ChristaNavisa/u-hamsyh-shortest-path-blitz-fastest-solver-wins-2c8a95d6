[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/competitions/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ChristaNavisa/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-r7/rank.svg)](https://make.fun/competitions/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ChristaNavisa/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-r7/reward.svg)](https://make.fun/competitions/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

A Python 3.13 single-source shortest path solver for large sparse directed
graphs with non-negative integer edge weights. It reads one case from
`/input/<id>.in` and writes one answer per query to `/output/<id>.out`.

## How it works

- One Dijkstra search per distinct query source, grouped by source, stopping
  as soon as every target of that source is settled.
- Exact integer arithmetic throughout (no floats), so answers past 2^53 stay
  exact. Unreachable targets answer `-1`; a query with `s == t` answers `0`.
- Speed levers, all aimed at the `cpu_us` score component:
  - CSR adjacency (flat `to`/`wt`/`next` lists with a `head` index), so the
    hot relaxation loop chases plain integer indexes instead of tuples.
  - Heap entries pack distance and node into a single int
    (`(d << 15) | u`), so no tuple is allocated per push.
  - Distance array is reset per source through a `touched` list only, never
    an O(N) clear — this keeps the many-sources hidden tests cheap.
  - Targets of a source are marked in a stamped array, so the per-pop target
    test is one list lookup; repeated query pairs are answered from the
    first occurrence instead of a second search.
  - Input is parsed once with `map(int, data.split())`; output is written
    in a single `join`.

## Performance (measured locally)

- Correct on all 4 kit examples (`ex1-brief`, `ex2-edges`, `ex3-single`,
  `p1-practice`): outputs byte-identical to `examples/reference`, and
  deterministic across two runs on `p1-practice`.
- `p1-practice` wall time on this machine: 124.4–129.6 ms over three runs
  (average 126.8 ms, Python startup included), versus 173 ms for the
  previous best version (r4) on the same local metric. The gap to the
  paid zone is a server `cpu_us` gap (live r6: #71 at 163.100 µs; paid
  cutoff #3 at 87.600 µs), and this revision attacks exactly that
  component with the levers above.

## Run

```sh
python3 -P -s main.py
```

The program reads the single case in `/input`, writes its answers to
`/output`, and exits. Standard library only, no network.
