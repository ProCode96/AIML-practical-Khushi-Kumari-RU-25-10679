"""Exp 6: Route recommendation using graph search."""
roads = {"Bhopal":["Indore","Sanchi"], "Indore":["Ujjain"], "Sanchi":["Vidisha"], "Vidisha":["Gwalior"], "Ujjain":["Gwalior"], "Gwalior":[]}
def routes(start, goal, path=None):
    path = (path or [start])
    if start == goal: return [path]
    result = []
    for nxt in roads.get(start, []):
        if nxt not in path: result += routes(nxt, goal, path+[nxt])
    return result
if __name__ == "__main__":
    for route in routes("Bhopal", "Gwalior"): print(" -> ".join(route))
