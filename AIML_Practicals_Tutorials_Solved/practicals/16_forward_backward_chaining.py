"""Exp 16: Forward and backward chaining over simple rules."""
rules=[({"fever","cough"},"possible_flu"),({"possible_flu","test_positive"},"flu_supported")]
facts={"fever","cough","test_positive"}
def forward(facts):
    known=set(facts); changed=True
    while changed:
        changed=False
        for conditions, conclusion in rules:
            if conditions<=known and conclusion not in known: known.add(conclusion); changed=True
    return known
def backward(goal, known):
    if goal in known: return True
    return any(conclusion==goal and all(backward(c,known) for c in conditions) for conditions,conclusion in rules)
if __name__ == "__main__":
    inferred=forward(facts); print("Forward facts:",sorted(inferred)); print("Backward proves flu_supported:",backward("flu_supported",facts))
