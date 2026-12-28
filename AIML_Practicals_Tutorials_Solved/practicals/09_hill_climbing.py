"""Exp 9: Hill climbing to maximize a numerical function."""
def objective(x): return -(x-5)**2 + 25
def hill_climb(start, step=0.1, iterations=1000):
    x=start
    for _ in range(iterations):
        candidates=[x-step,x+step]
        best=max(candidates,key=objective)
        if objective(best) <= objective(x): break
        x=best
    return x, objective(x)
if __name__ == "__main__": print("Best x and score:", hill_climb(0))
