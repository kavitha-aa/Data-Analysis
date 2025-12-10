# Data Analysis Project

## Project Overview
This Python project analyzes a dataset performance (`data.csv`).  
The main goals are to:
- Load and understand the dataset
- Clean missing values
- Calculate productivity 
- Summarize production by department

The project is divided into 4 scripts so each step is easy to follow.

## Project Files
- `step1_load.py`
- `step2_clean.py` 
- `step3_productivity.py` 
- `step4_advance.py` 
- `data.csv` - the dataset
- `README.md` - this file
- `python-project-checkpoint` - Jupyter notebook

## What Each Script Does

1. Load Data
- Opens `data.csv`
- Displays all columns
- Shows the first 5 rows

2. Clean Data
- Checks for missing values
- Fills numeric missing values with the column mean
- Fills text missing values with "Unknown"
- Shows the first 5 rows of cleaned data

3. Analyze Productivity
- Adds a new column `productivity = units_produced / hours_worked`
- Calculates total units produced per department
- Calculates average defects per department
- Prints the results

4. Analyze Productivity v2
- Repeats the same calculations as above
- Kept as a separate version for reference


## Step 1
1. Open VS Code.
2. Open your project folder (where your Python scripts are located).
3. Open the terminal in VS Code (View → Terminal).
4. Make sure you are in the project folder:

cd path/to/project/folder

## Step 2: Install Required Libraries
Install the libraries you need for this project using pip:

pip install pandas
pip install matplotlib
pip install seaborn

>This installs the libraries so your scripts can run.

## Step 3: Run the Scripts
1. Place `data.csv` in the same folder as the scripts
2. Run the scripts in order:

python step1_load.py
python step2_clean.py
python step3_productivity.py
python step4_advance.py

> Check the terminal output after each script.
