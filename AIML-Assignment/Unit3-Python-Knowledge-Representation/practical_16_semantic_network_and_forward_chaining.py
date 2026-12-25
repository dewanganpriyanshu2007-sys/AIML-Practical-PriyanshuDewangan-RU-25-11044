# Practical 16: Semantic network and forward chaining
# Run using Python 3.
# Practical 17: Rule-based legal eligibility checker

facts = {("is_a", "dog", "animal"), ("has", "dog", "legs")}
rules = [
    (("is_a", "X", "animal"), ("can", "X", "breathe")),
    (("is_a", "X", "dog"), ("is_a", "X", "animal"))
]
def forward_chain(facts, rules):
    facts = set(facts)
    changed = True
    while changed:
        changed = False
        for premise, conclusion in rules:
            for fact in list(facts):
                if fact[0] == premise[0] and fact[2] == premise[2]:
                    new_fact = (conclusion[0], fact[1], conclusion[2])
                    if new_fact not in facts:
                        facts.add(new_fact); changed = True
    return facts
for fact in sorted(forward_chain(facts, rules)):
    print(fact)
