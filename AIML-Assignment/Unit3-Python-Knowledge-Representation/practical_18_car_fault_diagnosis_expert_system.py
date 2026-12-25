# Practical 18: Car fault diagnosis expert system
# Run using Python 3.
# UNIT 4 — Reasoning Under Uncertainty and Game Playing (Python)

def diagnose(symptoms):
    rules = [
        ({"engine_not_start", "lights_dim"}, "Possible weak/dead battery"),
        ({"engine_cranks", "no_start"}, "Check fuel supply or ignition"),
        ({"overheating"}, "Check coolant level and radiator"),
        ({"brake_noise"}, "Inspect brake pads/discs"),
        ({"flat_tire"}, "Repair or replace the tyre")
    ]
    matches = [advice for conditions, advice in rules
               if conditions.issubset(symptoms)]
    return matches or ["Insufficient symptoms; inspect vehicle safely"]

symptoms = {"engine_not_start", "lights_dim"}
for result in diagnose(symptoms):
    print(result)
