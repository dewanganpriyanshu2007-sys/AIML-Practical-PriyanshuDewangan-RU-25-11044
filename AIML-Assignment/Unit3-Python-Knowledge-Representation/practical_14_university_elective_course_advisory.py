# Practical 14: University elective course advisory
# Run using Python 3.
# Practical 15: Unification and resolution (propositional example)

courses = {
    "Machine Learning": {"python", "math", "ai"},
    "Data Science": {"python", "statistics"},
    "Cyber Security": {"network", "security"},
    "Cloud Computing": {"network", "cloud"},
    "NLP": {"python", "ai", "language"}
}
interests = {"python", "ai", "math"}
ranked = sorted(
    ((len(skills & interests), name) for name, skills in courses.items()),
    reverse=True
)
for score, name in ranked:
    if score:
        print(name, "-> match score:", score)
