# Demo2.py: Load Cleaned DataFrame into PostgreSQL
import pandas as pd
from sqlalchemy import create_engine
from src.config import Config

# Load cleaned data (reuse Demo1 logic or load from HR.csv)
df = pd.read_csv("HR.csv")
df = df.dropna(subset=['MonthlyIncome'])
df['MonthlyIncome'] = pd.to_numeric(df['MonthlyIncome'], errors='coerce').fillna(0).astype(int)
df['DoubleMonthlyIncome'] = df['MonthlyIncome'] * 2
df['MonthlyIncomeNorm'] = (df['MonthlyIncome'] - df['MonthlyIncome'].min()) / (df['MonthlyIncome'].max() - df['MonthlyIncome'].min())

# 1. Create target table schema (optional, pandas will create if not exists)
# We'll use to_sql with if_exists='replace' to create/overwrite the table

table_name = 'monthly_income_demo'
engine = create_engine(Config.DATABASE_URL)

# 2. Insert data via to_sql
print(f'Loading DataFrame to PostgreSQL table: {table_name}')
df[['MonthlyIncome', 'DoubleMonthlyIncome', 'MonthlyIncomeNorm']].to_sql(table_name, engine, if_exists='replace', index=False)
print('Data loaded successfully!')

# 3. Retrieve and show data from PostgreSQL
df_from_db = pd.read_sql(f'SELECT * FROM {table_name}', engine)
print('\nSample from PostgreSQL:')
print(df_from_db.head())
