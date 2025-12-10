import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

# Suppress all FutureWarnings in Jupyter
warnings.simplefilter(action='ignore', category=FutureWarning)

# Load dataset
data = pd.read_csv("data.csv")

# Show all columns in the notebook
pd.set_option('display.max_columns', None)

# Step 1: Calculate defect-adjusted productivity
data['adjusted_productivity'] = (data['units_produced'] - data['defects']) / data['hours_worked']

# Step 2: Top 3 performers per department
top_performers = data.groupby('department').apply(lambda x: x.nlargest(3, 'adjusted_productivity'))

# Step 3: Department efficiency score (average adjusted productivity)
dept_efficiency = data.groupby('department')['adjusted_productivity'].mean()

# Step 4: Visualizations

# Bar plot of department efficiency (FutureWarning removed)
plt.figure(figsize=(8,5))
dept_df = dept_efficiency.reset_index()  # convert Series to DataFrame
sns.barplot(x='department', y='adjusted_productivity', data=dept_df, palette='viridis')
plt.title("Department Efficiency Score")
plt.ylabel("Adjusted Productivity")
plt.xlabel("Department")
plt.show()

# Scatter plot of units produced vs hours worked
plt.figure(figsize=(10,5))
sns.scatterplot(data=data, x='hours_worked', y='units_produced', hue='department', s=100)
plt.title("Units Produced vs Hours Worked by Department")
plt.show()

# Step 5: Export results to CSV
data.to_csv("cleaned_data_with_metrics.csv", index=False)
top_performers.to_csv("top_performers.csv")

# Step 6: Display results in notebook
print("Top 3 performers per department:")
print(top_performers[['worker_id', 'department', 'adjusted_productivity']])
print("\nDepartment efficiency score:")
print(dept_efficiency)
