"""Exp 13: Rule-based disease symptom checker (title-based task; educational only)."""
def assess(fever, cough, fatigue, rash=False):
    symptoms=sum([fever,cough,fatigue,rash])
    if symptoms>=3: return "Several symptoms present: seek professional medical assessment."
    if symptoms==0: return "No listed symptoms reported."
    return "Some symptoms present: monitor and consult a clinician if concerned."
if __name__ == "__main__":
    print(assess(fever=True,cough=True,fatigue=True))
