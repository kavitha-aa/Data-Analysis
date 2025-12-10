import pandas as pd

# Load the cleaned dataset
data = pd.read_csv("data.csv")

# Show all columns
pd.set_option('display.max_columns', None)

# Calculate productivity per worker
data['productivity'] = data['units_produced'] / data['hours_worked']

# Total units produced per department
units_per_department = data.groupby('department')['units_produced'].sum()

# Average defects per department
defects_per_department = data.groupby('department')['defects'].mean()

# Display results
print("Productivity per worker (first 5 rows):")
print(data[['worker_id', 'department', 'productivity']].head())

print("\nTotal units produced per department:")
print(units_per_department)

print("\nAverage defects per department:")
print(defects_per_department)
