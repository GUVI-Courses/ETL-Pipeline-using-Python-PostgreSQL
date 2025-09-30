from pathlib import Path
import pandas as pd

def extract_from_csv(file_path):
    if Path(file_path).exists():
        return pd.read_csv(file_path)
    else:
        raise FileNotFoundError(f"The file {file_path} does not exist.")

def extract_from_api(api_url):
    response = pd.read_json(api_url)
    return response

def extract_data(source, source_type='csv'):
    if source_type == 'csv':
        return extract_from_csv(source)
    elif source_type == 'api':
        return extract_from_api(source)
    else:
        raise ValueError("Unsupported source type. Use 'csv' or 'api'.")