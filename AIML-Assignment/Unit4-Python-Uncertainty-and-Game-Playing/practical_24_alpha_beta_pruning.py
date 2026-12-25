# Practical 24: Alpha-beta pruning
# Run using Python 3.
# UNIT 5 — Fundamentals of Machine Learning and AI Ethics (Python)

def alphabeta(node, depth, alpha, beta, maximizing, tree):
    if depth == 0 or node not in tree:
        return tree.get(node, node)  # leaf stores numeric value
    if maximizing:
        value = float("-inf")
        for child in tree[node]:
            value = max(value, alphabeta(child,depth-1,alpha,beta,False,tree))
            alpha = max(alpha,value)
            if alpha >= beta: break
        return value
    value = float("inf")
    for child in tree[node]:
        value = min(value, alphabeta(child,depth-1,alpha,beta,True,tree))
        beta = min(beta,value)
        if beta <= alpha: break
    return value

tree = {"A":["B","C"], "B":["D","E"], "C":["F","G"],
        "D":3,"E":5,"F":2,"G":9}
print("Optimal minimax value:", alphabeta("A",2,float("-inf"),
                                           float("inf"),True,tree))
