# Demo1.py: Data Transformation Demo for HR.csv
import pandas as pd

# Load HR.csv data
df = pd.read_csv("HR.csv")

print('Original Data:')
print(df[['MonthlyIncome']].head())

# Data Cleaning: Remove rows with missing MonthlyIncome
df = df.dropna(subset=['MonthlyIncome'])

# Formatting: Ensure MonthlyIncome is integer
df['MonthlyIncome'] = pd.to_numeric(df['MonthlyIncome'], errors='coerce').fillna(0).astype(int)

# Derived Column: Double MonthlyIncome
df['DoubleMonthlyIncome'] = df['MonthlyIncome'] * 2

# Normalization: Scale MonthlyIncome between 0 and 1
df['MonthlyIncomeNorm'] = (df['MonthlyIncome'] - df['MonthlyIncome'].min()) / (df['MonthlyIncome'].max() - df['MonthlyIncome'].min())

print('\nTransformed Data:')
print(df[['MonthlyIncome', 'DoubleMonthlyIncome', 'MonthlyIncomeNorm']].head())
