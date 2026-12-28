"""Exp 7: BFS shortest path in an unweighted graph."""
from collections import deque
graph = {"A":["B","C"],"B":["A","D","E"],"C":["A","F"],"D":["B"],"E":["B","F"],"F":["C","E"]}
def bfs_path(start, goal):
    q=deque([(start,[start])]); seen={start}
    while q:
        node,path=q.popleft()
        if node==goal: return path
        for nxt in graph.get(node,[]):
            if nxt not in seen: seen.add(nxt); q.append((nxt,path+[nxt]))
    return None
if __name__ == "__main__": print("Shortest path A to F:", bfs_path("A","F"))
