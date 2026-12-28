"""Exp 23: Bayesian-style exam performance estimate using a transparent score model."""
def predict(attendance, internal):
    # Illustrative weighted estimate, not a validated statistical model.
    score=.4*attendance + .6*internal
    label="Likely Pass" if score>=40 else "At Risk"
    return round(score,2),label
if __name__ == "__main__": print("Estimated score and outcome:",predict(85,72))
