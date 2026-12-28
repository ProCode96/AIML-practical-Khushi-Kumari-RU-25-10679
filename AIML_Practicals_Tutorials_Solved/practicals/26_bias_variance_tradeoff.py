"""Exp 26: Demonstrate under/overfitting tendency as model complexity increases."""
def errors(complexity):
    # Synthetic illustrative values, not measured model results.
    train=max(2,30-5*complexity)
    validation=8+(complexity-3)**2*2
    return train,validation
if __name__ == "__main__":
    for c in range(1,7): print("Complexity",c,"train error / validation error:",errors(c))
