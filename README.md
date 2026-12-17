# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/meviusorg5799/maze-py-20261217/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/meviusorg5799/maze-py-20261217/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for the make.fun bounty [Fastest Python 3.13 Maze Shortest-Path Solver](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

## Algorithm

Bidirectional level-by-level BFS from `S` and `E`, always expanding the
smaller frontier, over a single merged distance list (0 = open/unvisited,
1 = wall, A-side distance `d` stored as `d+2`, B-side as `-(d+2)`), so each
neighbor check is one list lookup. The maze block's own newline bytes become
the right-edge walls and one prepended wall row covers the top/left edges,
so neighbor checks need no bounds tests. A size-1 frontier chain-walks
through long corridors without level-list churn. A meeting found while
expanding a level is optimal once that level finishes.

Pure Python 3.13 standard library, offline, deterministic. Reads the single
file in `/input/`, writes the matching file in `/output/`, one shortest-path
length (or `-1`) per maze.
