# Practical 29: Confusion matrix and accuracy
# Run using Python 3.
# Practical 30: Loan approval classifier and metrics

# Actual: [1,1,1,0,0,0]; predicted: [1,1,0,1,0,0]
actual = [1,1,1,0,0,0]
pred   = [1,1,0,1,0,0]
TP = sum(a==1 and p==1 for a,p in zip(actual,pred))
TN = sum(a==0 and p==0 for a,p in zip(actual,pred))
FP = sum(a==0 and p==1 for a,p in zip(actual,pred))
FN = sum(a==1 and p==0 for a,p in zip(actual,pred))
accuracy = (TP+TN)/(TP+TN+FP+FN)
print("TP, TN, FP, FN:", TP,TN,FP,FN)
print("Accuracy:", round(accuracy*100,2), "%")
