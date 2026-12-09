[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/chenyunfeng0630-max/makefun-64-maze-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/chenyunfeng0630-max/makefun-64-maze-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz: Fastest Python Solver

Built for the [make.fun 64-Maze Blitz bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

Exact shortest-path solver for batches of grid mazes, written for
make.fun bounty `u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`.

## Run

Grading mode: the program reads the single `/input/<id>.in` file and
writes `/output/<id>.out`.

```sh
python3 main.py
```

Local sample check (stdin/stdout fallback):

```sh
python3 main.py < sample.txt
```

## Algorithm

Bidirectional breadth-first search on a flat grid padded with walls,
layer by layer. Neighbours are checked unrolled, with no per-cell
tuple, dict or set work. Distances live in two int arrays
(0 = unvisited, else distance+1), so a meeting of the two frontiers
gives the exact shortest length, or -1 when unreachable.

Input format: first line `T`, then per maze `R C` followed by `R`
lines of `C` characters (`.` open, `#` wall, `S` start, `E` exit).
Output: one line per maze, the fewest 4-directional steps, or -1.

Verified locally: public sample (`8`, `-1`), the 15 edge mazes,
and the 40-maze practice test (212,000 cells) in ~0.05 s, plus
1,000 random mazes checked against a reference BFS.
