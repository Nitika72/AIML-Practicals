# Experiment 18: Write a Python program to build a rule-based Expert System for Fault Diagnosis (e.g., car trouble) using IF-THEN production rules.

print("Car Fault Diagnosis Expert System")

battery = input("Is the battery working? (yes/no): ").lower()
engine = input("Does the engine start? (yes/no): ").lower()
fuel = input("Is fuel available? (yes/no): ").lower()
sound = input("Is there a clicking sound? (yes/no): ").lower()

if battery == "no":
    print("Diagnosis: Battery is dead or weak.")

elif fuel == "no":
    print("Diagnosis: Fuel tank is empty.")

elif engine == "no" and sound == "yes":
    print("Diagnosis: Possible starter motor problem.")

elif engine == "no":
    print("Diagnosis: Possible ignition or engine problem.")

else:
    print("Diagnosis: No major fault detected.")