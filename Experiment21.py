# Experiment 21: Write a Python program to handle uncertain reasoning by assigning and calculating confidence factors/probability weights to rule-based outcomes.

print("Uncertain Reasoning System")

symptoms = {
    "fever": 0.8,
    "cough": 0.7,
    "headache": 0.6
}

confidence = 0
total_weight = 0

for symptom, weight in symptoms.items():
    answer = input(f"Do you have {symptom}? (yes/no): ").lower()

    if answer == "yes":
        confidence += weight

    total_weight += weight

confidence_level = (confidence / total_weight) * 100

print("\nConfidence Factor:", round(confidence_level, 2), "%")

if confidence_level >= 70:
    print("Result: High confidence in the outcome.")
elif confidence_level >= 40:
    print("Result: Medium confidence in the outcome.")
else:
    print("Result: Low confidence in the outcome.")