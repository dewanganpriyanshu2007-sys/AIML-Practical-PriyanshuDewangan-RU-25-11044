# Practical 17: Rule-based legal eligibility checker
# Run using Python 3.
# Practical 18: Car fault diagnosis expert system

def eligibility(age, has_license=False, qualified=False):
    result = {
        "voting": age >= 18,
        "driving": age >= 18 and has_license,
        "employment_example": age >= 18 and qualified
    }
    return result

print(eligibility(20, has_license=True, qualified=True))
# Simplified educational rules only; actual laws and requirements vary.
