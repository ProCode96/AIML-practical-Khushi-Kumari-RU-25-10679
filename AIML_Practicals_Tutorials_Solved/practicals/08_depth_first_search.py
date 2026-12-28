"""Exp 8: DFS traversal."""
graph={"A":["B","C"],"B":["D","E"],"C":["F"],"D":[],"E":["F"],"F":[]}
def dfs(start, seen=None):
    seen=seen or set()
    if start in seen: return []
    seen.add(start); order=[start]
    for nxt in graph.get(start,[]): order += dfs(nxt,seen)
    return order
if __name__ == "__main__": print("DFS order:", dfs("A"))
