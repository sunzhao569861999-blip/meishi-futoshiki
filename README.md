# Futoshiki Blitz Solver

A fast exact Futoshiki solver in pure Python: N x N Latin grids
(4 to 8) with inequality clues, solved in batches. Backtracking with
row/column bitmasks, inequality bounds folded into each cell's
candidate mask, and most-constrained-cell-first branching, so even
sparse 8 x 8 puzzles fall quickly.

[![make.fun](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

## Running it

```bash
python3 main.py
```

It reads every `/input/<id>.in` batch (first line T, then per puzzle
`N K`, the grid with 0 for blanks, and K inequality lines
`r1 c1 r2 c2` meaning grid[r1][c1] < grid[r2][c2]) and writes each
solved grid to `/output/<id>.out`. With no input files it reads the
same format from stdin and writes to stdout. No packages, no network.

[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/sunzhao569861999-blip/meishi-futoshiki/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/sunzhao569861999-blip/meishi-futoshiki/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
