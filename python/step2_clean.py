import pandas as pd

# Load the dataset
data = pd.read_csv("data.csv")

# Show all columns
pd.set_option('display.max_columns', None)

# Check for missing values
print("Missing values in each column:")
print(data.isnull().sum())

# Fill missing numeric values with the column mean 
numeric_cols = data.select_dtypes(include='number').columns
data[numeric_cols] = data[numeric_cols].fillna(data[numeric_cols].mean())

# Fill missing text columns with "Unknown" 
categorical_cols = data.select_dtypes(include='object').columns
data[categorical_cols] = data[categorical_cols].fillna("Unknown")

# Display only the first 5 rows of the cleaned data
print("\nCleaned data preview (first 5 rows):")
print(data.head())
