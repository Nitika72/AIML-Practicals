# Experiment 28: Write a Python program to demonstrate the Bias-Variance tradeoff by testing a classifier with varying complexity/thresholds.

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Generate Dataset
X, y = make_moons(n_samples=300, noise=0.25, random_state=42)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Test different model complexities
depths = [1, 2, 3, 5, 10, None]

print("Bias-Variance Tradeoff")
print("\nDepth\tTraining Accuracy\tTesting Accuracy")

for depth in depths:
    model = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )

    model.fit(X_train, y_train)

    train_prediction = model.predict(X_train)
    test_prediction = model.predict(X_test)

    train_accuracy = accuracy_score(y_train, train_prediction)
    test_accuracy = accuracy_score(y_test, test_prediction)

    print(
        depth,
        "\t",
        round(train_accuracy, 2),
        "\t\t\t",
        round(test_accuracy, 2)
    )