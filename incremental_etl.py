
import pandas as pd

def incremental_load(raw_path, staging_path, last_run_date):
    df = pd.read_csv(raw_path)
    df['updated_at'] = pd.to_datetime(df['updated_at'])
    incremental_df = df[df['updated_at'] > last_run_date]
    incremental_df.to_csv(staging_path, index=False)
