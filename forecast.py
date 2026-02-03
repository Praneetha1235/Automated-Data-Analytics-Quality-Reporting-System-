
import pandas as pd
from sklearn.linear_model import LinearRegression

def run_forecast(data_path):
    df = pd.read_csv(data_path)
    X = df[['time_index']]
    y = df['metric_value']
    model = LinearRegression()
    model.fit(X, y)
    df['prediction'] = model.predict(X)
    return df
