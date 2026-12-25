# Practical 27: Student exam performance prediction
# Run using Python 3.
# Practical 28: Bias-variance demonstration with model complexity

def predict(attendance, internal):
    if attendance >= 75 and internal >= 20:
        return "Likely to pass"
    return "At risk"

students = [(90,25),(68,22),(80,12)]
for attendance, internal in students:
    print(attendance, internal, predict(attendance, internal))
