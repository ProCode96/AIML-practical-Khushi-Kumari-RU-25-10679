"""Exp 17: Rule-based legal eligibility examples; illustrative thresholds only."""
def voting(age): return age>=18
def driving(age, has_licence): return age>=18 and has_licence
def employment(age, qualified): return age>=18 and qualified
if __name__ == "__main__":
    age=20
    print("Voting eligible:",voting(age))
    print("Driving eligible:",driving(age,True))
    print("Employment eligible:",employment(age,True))
