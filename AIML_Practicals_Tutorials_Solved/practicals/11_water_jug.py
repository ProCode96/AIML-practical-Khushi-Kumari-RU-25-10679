"""Exp 11: Water Jug Problem using BFS (title-based task)."""
from collections import deque
def solve(cap_a=4, cap_b=3, target=2):
    start=(0,0); q=deque([(start,[start])]); seen={start}
    while q:
        (a,b),path=q.popleft()
        if a==target or b==target: return path
        pour=min(a,cap_b-b); pour2=min(b,cap_a-a)
        nxt=[(cap_a,b),(a,cap_b),(0,b),(a,0),(a-pour,b+pour),(a+pour2,b-pour2)]
        for s in nxt:
            if s not in seen: seen.add(s); q.append((s,path+[s]))
    return None
if __name__ == "__main__":
    print("State sequence (4L, 3L):")
    for state in solve(): print(state)
