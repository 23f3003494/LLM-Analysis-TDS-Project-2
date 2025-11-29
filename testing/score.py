import pandas as pd

# Load CSV
df = pd.read_csv("./demo-audio-data (1).csv")

# Flatten all numeric values in the entire CSV
numeric_values = df.select_dtypes(include='number').values.flatten()

# Sum all values >= 26764
result = numeric_values[numeric_values >= 26764].sum()

print("Sum of values >= 26764:", result)
