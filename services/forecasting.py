
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def forecast_expense(df):
    df = df.copy()
    df['idx'] = range(len(df))
    X = df[['idx']]
    y = df['amount']
    model = LinearRegression().fit(X, y)
    next_idx = np.array([[len(df)]])
    return float(model.predict(next_idx)[0])
