# Experiment 30: Write a Python program to implement a simple distance-based or rule-based classification algorithm for a Loan Approval system and evaluate it using precision, recall, and F1-score.

from sklearn.metrics import precision_score, recall_score, f1_score

# Dataset
# [Income, Credit Score]
data = [
    [50000, 750],
    [30000, 600],
    [80000, 800],
    [25000, 550],
    [60000, 720],
    [40000, 650]
]

# Actual Loan Approval
actual = [1, 0, 1, 0, 1, 0]

predicted = []

# Rule-Based Classification
for income, credit_score in data:

    if income >= 40000 and credit_score >= 700:
        predicted.append(1)

    else:
        predicted.append(0)

print("Loan Approval Prediction")
print("Actual Values:   ", actual)
print("Predicted Values:", predicted)

# Evaluation Metrics
precision = precision_score(actual, predicted, zero_division=0)
recall = recall_score(actual, predicted, zero_division=0)
f1 = f1_score(actual, predicted, zero_division=0)

print("\nPrecision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1-Score:", round(f1, 2))