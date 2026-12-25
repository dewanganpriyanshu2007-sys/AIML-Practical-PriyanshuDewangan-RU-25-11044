# Practical 19: Bayes theorem
# Run using Python 3.
# Practical 20: Burglary-alarm Bayesian network joint probability

# P(D)=0.01, P(+|D)=0.95, P(+|not D)=0.05
prior = 0.01
sensitivity = 0.95
false_positive = 0.05
p_positive = sensitivity*prior + false_positive*(1-prior)
posterior = sensitivity*prior / p_positive
print("P(positive) =", round(p_positive, 4))
print("P(disease | positive) =", round(posterior, 4))
