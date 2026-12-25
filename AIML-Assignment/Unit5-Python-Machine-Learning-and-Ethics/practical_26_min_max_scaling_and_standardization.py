# Practical 26: Min-Max scaling and standardization
# Run using Python 3.
# Practical 27: Student exam performance prediction

from sklearn.preprocessing import MinMaxScaler, StandardScaler
data = [[10],[20],[30],[40],[50]]
print("Min-Max:", MinMaxScaler().fit_transform(data).ravel())
print("Standard:", StandardScaler().fit_transform(data).ravel())
