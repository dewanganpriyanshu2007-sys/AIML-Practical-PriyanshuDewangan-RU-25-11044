# Practical 13: Blocks World state validation
# Run using Python 3.
# Practical 14: University elective course advisory

def valid_state(on, on_table, clear):
    blocks = set(on_table) | set(clear)
    for a, b in on:
        blocks.update([a, b])
    # A block cannot be on itself and cannot support two blocks.
    if any(a == b for a, b in on):
        return False
    if len({b for _, b in on}) != len(on):
        return False
    # No block can be both on table and on another block.
    if any(a in on_table for a, _ in on):
        return False
    # Each block has at most one support; detect cycles.
    parent = {a: b for a, b in on}
    for start in blocks:
        seen, x = set(), start
        while x in parent:
            if x in seen:
                return False
            seen.add(x)
            x = parent[x]
    return True

on = [('B', 'A'), ('C', 'B')]
on_table = ['A']
clear = ['C']
print("Valid state:", valid_state(on, on_table, clear))
