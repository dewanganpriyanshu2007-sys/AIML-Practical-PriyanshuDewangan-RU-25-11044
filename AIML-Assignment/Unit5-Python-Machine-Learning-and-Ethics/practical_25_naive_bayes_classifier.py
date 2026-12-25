# Practical 25: Naive Bayes classifier
# Run using Python 3.
# Practical 26: Min-Max scaling and standardization

from sklearn.naive_bayes import GaussianNB
X = [[1,20],[2,21],[8,35],[9,36],[1,19],[8,34]]
y = ["no","no","yes","yes","no","yes"]
model = GaussianNB()
model.fit(X,y)
print("Prediction:", model.predict([[7,33]])[0])
print("Probabilities:", model.predict_proba([[7,33]]))
