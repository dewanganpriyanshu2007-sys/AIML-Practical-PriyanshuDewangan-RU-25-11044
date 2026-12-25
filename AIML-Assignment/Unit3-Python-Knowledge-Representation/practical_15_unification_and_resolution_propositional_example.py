# Practical 15: Unification and resolution (propositional example)
# Run using Python 3.
# Practical 16: Semantic network and forward chaining

# Resolution: (P OR Q), (NOT P OR R), (NOT Q), (NOT R)
# Resolving the clauses eventually produces the empty clause.
def resolve(c1, c2):
    result = []
    for lit in c1:
        if ("~" + lit) in c2:
            result.append((set(c1) - {lit}) | (set(c2) - {"~" + lit}))
        if lit.startswith("~") and lit[1:] in c2:
            result.append((set(c1) - {lit}) | (set(c2) - {lit[1:]}))
    return [frozenset(x) for x in result]

clauses = [frozenset({"P","Q"}), frozenset({"~P","R"}),
           frozenset({"~Q"}), frozenset({"~R"})]
known = set(clauses)
changed = True
while changed:
    changed = False
    current = list(known)
    for i in range(len(current)):
        for j in range(i+1, len(current)):
            for new_clause in resolve(current[i], current[j]):
                if not new_clause:
                    print("Contradiction found: theorem proved by refutation")
                    raise SystemExit
                if new_clause not in known:
                    known.add(new_clause); changed = True
print("No contradiction derived")
