import pandas as pd

# Load dataset
df = pd.read_csv("metadata.csv")

# Inspect data
print(df.shape)
print(df.head())
print(df.info())

# Check missing values
print(df.isnull().sum())
