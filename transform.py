from typing import Any
import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.dropna()  # Remove rows with null values
    df = df.reset_index(drop=True)  # Reset index after dropping rows
    return df

def transform_data_types(df: pd.DataFrame, column_types: dict) -> pd.DataFrame:
    for column, dtype in column_types.items():
        df[column] = df[column].astype(dtype)
    return df

def create_derived_columns(df: pd.DataFrame) -> pd.DataFrame:
    df['new_column'] = df['MonthlyIncome'] * 2  # Example transformation using 'Age'
    return df

def normalize_data(df: pd.DataFrame) -> pd.DataFrame:
    return (df - df.mean()) / df.std()  # Normalize the dataset

def transform(df: pd.DataFrame, column_types: dict) -> pd.DataFrame:
    df = clean_data(df)
    df = transform_data_types(df, column_types)
    df = create_derived_columns(df)
    df = normalize_data(df)
    return df