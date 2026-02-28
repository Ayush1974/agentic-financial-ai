
import sqlite3
import pandas as pd
from services.categorizer import categorize
from services.anomaly_detector import detect_anomalies
from services.forecasting import forecast_expense
from services.vector_store import build_index, search

DB_PATH = "db/transactions.db"

def get_all_transactions(_=None):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM transactions", conn)
    conn.close()
    build_index(df['description'].tolist())
    return df.to_string(index=False)

def summarize_expenses(_=None):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM transactions", conn)
    conn.close()
    df["category"] = df["description"].apply(categorize)
    summary = df.groupby("category")["amount"].sum()
    return summary.to_string()

def anomaly_report(_=None):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM transactions", conn)
    conn.close()
    anomalies = detect_anomalies(df)
    return anomalies.to_string(index=False)

def semantic_search(query):
    return str(search(query))

def budget_forecast(_=None):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM transactions", conn)
    conn.close()
    return f"Next predicted expense: {forecast_expense(df)}"
