"""Exp 24: Label and categorize Iris-like sample records (no external dataset required)."""
samples=[(5.1,3.5,1.4,0.2),(6.0,2.9,4.5,1.5),(6.7,3.1,5.6,2.4)]
def label(sepal_l, sepal_w, petal_l, petal_w):
    if petal_l<2.5: return "setosa"
    if petal_l<5.0: return "versicolor"
    return "virginica"
if __name__ == "__main__":
    for row in samples: print(row,"->",label(*row))
