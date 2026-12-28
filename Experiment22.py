# Experiment 22: Write a Python program to implement a probabilistic model that predicts weather conditions based on humidity and temperature observations.

print("Weather Prediction System")

temperature = float(input("Enter temperature in Celsius: "))
humidity = float(input("Enter humidity percentage: "))

# Probabilistic rules
if humidity >= 80 and temperature <= 25:
    weather = "Rainy"
    probability = 0.90

elif humidity >= 70:
    weather = "Cloudy"
    probability = 0.80

elif temperature >= 30 and humidity < 50:
    weather = "Sunny"
    probability = 0.90

else:
    weather = "Partly Cloudy"
    probability = 0.70

print("\nPredicted Weather:", weather)
print("Prediction Probability:", probability * 100, "%")