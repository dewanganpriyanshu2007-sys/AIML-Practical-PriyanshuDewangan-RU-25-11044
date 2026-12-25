# Practical 21: Confidence-factor reasoning
# Run using Python 3.
# Practical 22: Weather prediction using probabilities

rules = [
    ({"fever", "cough"}, ("flu", 0.80)),
    ({"fever", "body_pain"}, ("viral_infection", 0.70)),
    ({"sneezing"}, ("allergy", 0.60))
]
observed = {"fever", "cough", "body_pain"}
scores = {}
for conditions, (conclusion, confidence) in rules:
    if conditions.issubset(observed):
        scores[conclusion] = confidence
for condition, score in sorted(scores.items(), key=lambda x: -x[1]):
    print(condition, "confidence:", score)
# Illustrative confidence weights, not medical diagnosis.
