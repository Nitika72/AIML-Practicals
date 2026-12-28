# Experiment 25: Write a Python program (using scikit-learn or NumPy) to compute probabilities using the Naive Bayes Classification approach for a small dataset.

from sklearn.naive_bayes import GaussianNB

# Dataset: [Hours Studied, Attendance]
X = [
    [8, 90],
    [7, 85],
    [2, 40],
    [3, 50],
    [9, 95],
    [1, 30]
]

# 1 = Pass, 0 = Fail
y = [1, 1, 0, 0, 1, 0]

model = GaussianNB()

model.fit(X, y)

# Predict for a new student
student = [[6, 80]]

prediction = model.predict(student)
probability = model.predict_proba(student)

print("Naive Bayes Classification")

if prediction[0] == 1:
    print("Prediction: Student will Pass")
else:
    print("Prediction: Student will Fail")

print("Probability of Fail:", round(probability[0][0], 4))
print("Probability of Pass:", round(probability[0][1], 4))