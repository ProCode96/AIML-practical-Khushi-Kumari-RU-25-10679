# Unit 3 – Knowledge Representation and Reasoning

## 7. Five English sentences in logic
1. All humans are mortal: `∀x (Human(x) → Mortal(x))`.
2. Socrates is human: `Human(Socrates)`.
3. Some student likes AI: `∃x (Student(x) ∧ Likes(x, AI))`.
4. Every student studies at least one subject: `∀x (Student(x) → ∃y (Subject(y) ∧ Studies(x,y)))`.
5. No bird is a mammal: `∀x (Bird(x) → ¬Mammal(x))`.

## 8. Resolution refutation example
Prove Q from `(P → Q)` and `P`. Convert implication to clauses: `¬P ∨ Q`, and `P`. Negate the goal Q, adding `¬Q`. Resolve `(¬P ∨ Q)` with `¬Q` to get `¬P`. Resolve `¬P` with `P` to get the empty clause `□`. Contradiction proves Q.

## 9. Five IF-THEN car diagnosis rules
1. IF engine does not crank AND lights are dim THEN battery may be discharged.
2. IF engine cranks AND fuel gauge is empty THEN refuel.
3. IF engine overheats AND coolant is low THEN inspect coolant leak.
4. IF brake pedal feels soft THEN inspect brake fluid and braking system immediately.
5. IF engine starts then stalls AND air filter is clogged THEN inspect/replace air filter.
These are initial troubleshooting rules, not a substitute for a qualified mechanic.
