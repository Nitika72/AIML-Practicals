# Experiment 19: Write a Python program to calculate conditional and posterior probabilities using Bayes' Theorem for a given diagnostic scenario.

# Bayes' Theorem:
# P(Disease|Positive) = P(Positive|Disease) * P(Disease) / P(Positive)

p_disease = 0.01
p_positive_given_disease = 0.95
p_positive_given_no_disease = 0.05

p_no_disease = 1 - p_disease

p_positive = (
    p_positive_given_disease * p_disease
    + p_positive_given_no_disease * p_no_disease
)

posterior = (
    p_positive_given_disease * p_disease
) / p_positive

print("Bayes' Theorem")
print("P(Disease):", p_disease)
print("P(Positive):", round(p_positive, 4))
print("P(Disease | Positive):", round(posterior, 4))
print("Posterior Probability:", round(posterior * 100, 2), "%")