# Experiment 26: Write a Python program (using pandas/scikit-learn) to normalize numerical data using Min-Max Scaling and Standardization.

import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Sample Dataset
data = {
    'Age': [18, 20, 22, 25, 30],
    'Marks': [50, 60, 70, 80, 90]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Min-Max Scaling
minmax = MinMaxScaler()
minmax_data = minmax.fit_transform(df)

print("\nMin-Max Scaling:")
print(pd.DataFrame(minmax_data, columns=df.columns))

# Standardization
standard = StandardScaler()
standard_data = standard.fit_transform(df)

print("\nStandardization:")
print(pd.DataFrame(standard_data, columns=df.columns))