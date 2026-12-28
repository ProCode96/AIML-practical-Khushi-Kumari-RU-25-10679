"""Exp 25: Rule-based loan approval classifier."""
def approve(income, credit_score, debt_ratio):
    reasons=[]
    if income<25000: reasons.append("income below threshold")
    if credit_score<650: reasons.append("credit score below threshold")
    if debt_ratio>.4: reasons.append("debt ratio too high")
    return (not reasons),reasons
if __name__ == "__main__": print(approve(50000,710,.25))
