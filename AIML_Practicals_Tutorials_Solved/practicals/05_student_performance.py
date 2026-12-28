"""Exp 5: Rule-based student classification."""
marks = {"Asha": 92, "Ravi": 68, "Meera": 31, "Kabir": 81}
def classify(score):
    if score >= 85: return "Topper"
    if score >= 40: return "Average/Pass"
    return "Fail"
if __name__ == "__main__":
    for student, score in marks.items(): print(student, score, classify(score))
