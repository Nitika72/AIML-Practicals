# Experiment 29: Write a Python program to calculate the accuracy of a classifier using a confusion matrix (True Positive, True Negative, False Positive, False Negative) and display the accuracy percentage.

from sklearn.metrics import confusion_matrix, accuracy_score

# Actual Values
actual = [1, 0, 1, 1, 0, 0, 1, 0]

# Predicted Values
predicted = [1, 0, 1, 0, 0, 1, 1, 0]

# Generate Confusion Matrix
cm = confusion_matrix(actual, predicted)

tn, fp, fn, tp = cm.ravel()

print("Confusion Matrix:")
print(cm)

print("\nTrue Positive (TP):", tp)
print("True Negative (TN):", tn)
print("False Positive (FP):", fp)
print("False Negative (FN):", fn)

# Calculate Accuracy
accuracy = accuracy_score(actual, predicted)

print("\nAccuracy:", round(accuracy * 100, 2), "%")