import pandas as pd

# Load the data
data = pd.read_csv("data.csv")

# Show all columns
pd.set_option('display.max_columns', None)

# Display only the first 5 rows
print(data.head())
