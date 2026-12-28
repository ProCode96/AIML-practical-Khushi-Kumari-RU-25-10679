"""Exp 15: Demonstration of unification and resolution (small propositional example)."""
def unify(pattern, value, env=None):
    env={} if env is None else env
    if pattern.startswith("?"):
        if pattern in env: return env if env[pattern]==value else None
        env[pattern]=value; return env
    return env if pattern==value else None
if __name__ == "__main__":
    print("Unify ?x with Socrates:", unify("?x","Socrates"))
    print("Resolution: (P OR Q) AND (NOT P) entails Q by resolving P and NOT P.")
