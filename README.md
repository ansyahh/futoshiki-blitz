# Futoshiki Blitz

Entry for the make.fun bounty "Futoshiki Blitz: Fastest Inequality Grid Solver".

[![make.fun · u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/ansyahh/futoshiki-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/ansyahh/futoshiki-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Bounty: https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989

`main.py` (Python 3.13, standard library only) reads the batch of Futoshiki
puzzles from `/input/<id>.in` and writes the solved grids to
`/output/<id>.out`. Each cell's possible values are kept as a bitmask.
A work queue propagates every domain shrink: a singleton value leaves its
row and column, and each inequality trims the smaller cell below the larger
cell's maximum and the larger cell above the smaller cell's minimum, so
bounds carry through empty cells. After the queue drains, a hidden-single
scan over every row and column assigns any value that fits in only one
cell, and propagation resumes. Search then branches on the undecided cell
with the fewest remaining values, copying the mask list per branch.
