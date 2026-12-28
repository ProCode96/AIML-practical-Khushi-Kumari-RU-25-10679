# Unit 2 – Problem Solving and Searching

## 4. 8-puzzle state space; BFS and DFS trace
A state is a 3×3 arrangement of tiles with 0 as blank. Legal actions move 0 up/down/left/right when possible. Example start:
`1 2 3 / 4 0 6 / 7 5 8`; goal: `1 2 3 / 4 5 6 / 7 8 0`.
BFS explores all states at depth 0, then depth 1, depth 2, etc.; it returns a shortest path when every move has equal cost. DFS follows one successor deeply, backtracks at dead ends, and is not guaranteed to return a shortest path. Keep a visited set to avoid cycles.

## 5. A* with Manhattan distance
For each numbered tile, Manhattan distance is `|current row - goal row| + |current column - goal column|`; ignore blank 0. A* selects the state with minimum `f(n)=g(n)+h(n)`, where g is moves so far and h is total Manhattan distance. For the example above, move blank right gives `1 2 3 / 4 6 0 / 7 5 8` (not necessarily optimal next); moving blank down gives `1 2 3 / 4 5 6 / 7 0 8`, whose h=1, then right reaches goal with h=0. The exact expansion order depends on tie-breaking.

## 6. Minimax and alpha-beta pruning
Minimax assumes both players choose optimally: MAX selects the largest child value; MIN selects the smallest. Example leaf values `[3,5]` and `[2,9]`: MIN values are 3 and 2; root MAX chooses 3. Alpha is MAX's best guaranteed value; beta is MIN's best. Prune a branch when `alpha >= beta`, because it cannot affect the final choice. Alpha-beta gives the same decision as minimax but may examine fewer leaves.
