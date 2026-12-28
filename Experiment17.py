# Experiment 17: Write a Python program for a Legal Eligibility Checker that determines voting, driving, or employment eligibility using rule-based reasoning.

age = int(input("Enter your age: "))

print("\nLegal Eligibility Checker")

# Voting Eligibility
if age >= 18:
    print("Voting: Eligible")
else:
    print("Voting: Not Eligible")

# Driving Eligibility
if age >= 18:
    print("Driving: Eligible")
else:
    print("Driving: Not Eligible")

# Employment Eligibility
if age >= 18:
    print("Employment: Eligible")
else:
    print("Employment: Not Eligible")