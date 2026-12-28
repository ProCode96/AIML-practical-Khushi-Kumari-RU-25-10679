"""Exp 1: Student-course knowledge base using facts and queries."""
enrolments = {
    "Asha": ["Artificial Intelligence", "Python"],
    "Ravi": ["Machine Learning", "Python"],
    "Meera": ["Artificial Intelligence", "Data Science"],
}
def enrolled(student, course):
    return course in enrolments.get(student, [])
def students_in(course):
    return [s for s, courses in enrolments.items() if course in courses]
if __name__ == "__main__":
    print("Asha enrolled in Python:", enrolled("Asha", "Python"))
    print("Students in Artificial Intelligence:", students_in("Artificial Intelligence"))
