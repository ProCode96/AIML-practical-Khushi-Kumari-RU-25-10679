"""Exp 4: Timetable knowledge base and queries."""
timetable = [
    {"day":"Monday","time":"09:00","faculty":"Dr Rao","subject":"AI","room":"A-101"},
    {"day":"Monday","time":"11:00","faculty":"Ms Sen","subject":"Python","room":"Lab-2"},
    {"day":"Tuesday","time":"10:00","faculty":"Dr Rao","subject":"ML","room":"A-103"},
]
def find(**criteria):
    return [entry for entry in timetable if all(entry.get(k)==v for k,v in criteria.items())]
if __name__ == "__main__":
    print("Classes by Dr Rao:", find(faculty="Dr Rao"))
    print("Where is Python?", find(subject="Python"))
    print("Classes in A-101:", find(room="A-101"))
