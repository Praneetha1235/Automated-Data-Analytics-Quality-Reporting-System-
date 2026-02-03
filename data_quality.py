
import pandas as pd

def validate_data(df):
    errors = []
    if df.isnull().any().any():
        errors.append("Null values detected")
    if df.duplicated().any():
        errors.append("Duplicate records detected")
    return errors
