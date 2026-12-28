"""Exp 20: Confidence-weighted rule outcomes."""
rules=[("fever",.6,"infection"),("cough",.5,"infection"),("rash",.7,"allergy")]
def confidence(observations, conclusion):
    values=[c for fact,c,out in rules if fact in observations and out==conclusion]
    return 1-math.prod(1-v for v in values) if values else 0.0
import math
if __name__ == "__main__":
    print("Confidence infection:",round(confidence({"fever","cough"},"infection"),3))
