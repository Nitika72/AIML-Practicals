# Experiment 20: Write a Python program (using probability tables or a library such as pgmpy) to implement a simple Bayesian Network (e.g., the Burglary-Alarm problem) and compute joint and posterior probabilities.

# Bayesian Network: Burglary -> Alarm <- Earthquake

P_B = 0.001
P_E = 0.002

# Probability of alarm given burglary and earthquake
P_A_BE = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001
}

def joint_probability(b, e, a):
    p_b = P_B if b else 1 - P_B
    p_e = P_E if e else 1 - P_E

    p_alarm = P_A_BE[(b, e)]
    p_a = p_alarm if a else 1 - p_alarm

    return p_b * p_e * p_a


# Calculate joint probability
joint = joint_probability(True, False, True)

print("Joint Probability P(Burglary, No Earthquake, Alarm):")
print(round(joint, 8))

# Calculate posterior probability P(Burglary | Alarm)
p_alarm = 0

for b in [True, False]:
    for e in [True, False]:
        p_alarm += joint_probability(b, e, True)

p_burglary_alarm = 0

for e in [True, False]:
    p_burglary_alarm += joint_probability(True, e, True)

posterior = p_burglary_alarm / p_alarm

print("\nPosterior Probability P(Burglary | Alarm):")
print(round(posterior, 4))
print("Percentage:", round(posterior * 100, 2), "%")