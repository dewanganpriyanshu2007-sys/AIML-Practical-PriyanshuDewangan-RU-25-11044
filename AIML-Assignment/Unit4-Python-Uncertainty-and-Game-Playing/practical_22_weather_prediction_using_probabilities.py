# Practical 22: Weather prediction using probabilities
# Run using Python 3.
# Practical 23: Tic-Tac-Toe Minimax agent

# Naive Bayes-style categorical example.
data = [
    ("high","hot","rain"), ("high","mild","rain"),
    ("normal","mild","sun"), ("normal","hot","sun"),
    ("high","hot","rain"), ("normal","cold","sun")
]
def predict(humidity, temperature):
    classes = {row[2] for row in data}
    scores = {}
    for c in classes:
        rows = [r for r in data if r[2] == c]
        # Laplace-smoothed conditional likelihoods
        p = len(rows)/len(data)
        for index, value, k in [(0,humidity,2),(1,temperature,3)]:
            count = sum(r[index] == value for r in rows)
            p *= (count+1)/(len(rows)+k)
        scores[c] = p
    return max(scores, key=scores.get), scores
print(predict("high","hot"))
