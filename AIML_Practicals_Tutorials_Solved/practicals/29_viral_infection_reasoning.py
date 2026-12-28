"""Exp 29: Symptom-based viral infection risk reasoning (not medical diagnosis)."""
def assess(fever, cough, fatigue, covid_test="Not Available", blood_report="Pending"):
    score=sum([fever,cough,fatigue])
    if covid_test.lower()=="positive": return "Test positive: contact a healthcare professional."
    if score==3: return "Several symptoms present; medical evaluation/testing is recommended."
    if score>=1: return "Some symptoms present; monitor and seek clinical advice if needed."
    return "No listed symptoms; this is not a guarantee of absence of infection."
if __name__ == "__main__":
    print(assess(True,True,True))
