# Practical 28: Bias-variance demonstration with model complexity
# Run using Python 3.
# Practical 29: Confusion matrix and accuracy

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.datasets import make_moons

X, y = make_moons(n_samples=300, noise=0.25, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X,y,test_size=.3,random_state=2)
for depth in [1,2,3,5,None]:
    model = DecisionTreeClassifier(max_depth=depth, random_state=1)
    model.fit(Xtr,ytr)
    print("depth", depth,
          "train accuracy", round(accuracy_score(ytr,model.predict(Xtr)),3),
          "test accuracy", round(accuracy_score(yte,model.predict(Xte)),3))
# Shallow tree: often underfits (high bias); very deep tree may overfit (high variance).
