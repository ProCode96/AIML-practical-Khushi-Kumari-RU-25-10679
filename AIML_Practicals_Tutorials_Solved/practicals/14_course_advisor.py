"""Exp 14: Elective course recommendation."""
catalog={"AI":["Python","Mathematics"],"Data Science":["Statistics","Python"],"Cybersecurity":["Networking","Programming"]}
def recommend(interests, skills):
    ranked=[]
    for course, needs in catalog.items():
        score=len(set(interests)&{course}) + len(set(skills)&set(needs))
        ranked.append((score,course,needs))
    return sorted(ranked,reverse=True)
if __name__ == "__main__":
    for item in recommend(["AI","Data Science"],["Python"]): print(item)
