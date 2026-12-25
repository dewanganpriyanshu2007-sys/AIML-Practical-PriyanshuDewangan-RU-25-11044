# Practical 30: Loan approval classifier and metrics
# Run using Python 3.
from sklearn.metrics import precision_score, recall_score, f1_score

# Rule-based prediction: approve if income >= 30000 and credit score >= 650.
applicants = [(40000,700),(25000,680),(50000,600),(35000,720),(20000,580)]
actual = [1,0,0,1,0]
pred = [int(income >= 30000 and credit >= 650)
        for income,credit in applicants]
print("Predictions:", pred)
print("Precision:", round(precision_score(actual,pred,zero_division=0),2))
print("Recall:", round(recall_score(actual,pred,zero_division=0),2))
print("F1-score:", round(f1_score(actual,pred,zero_division=0),2))
