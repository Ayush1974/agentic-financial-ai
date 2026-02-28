
import pandas as pd
import sqlite3
import os

DB_PATH = "db/transactions.db"

def load_transactions(csv_path="data/transactions.csv"):
    os.makedirs("db", exist_ok=True)
    if not os.path.exists(csv_path):
        return
    df = pd.read_csv(csv_path)
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("transactions", conn, if_exists="replace", index=False)
    conn.close()
