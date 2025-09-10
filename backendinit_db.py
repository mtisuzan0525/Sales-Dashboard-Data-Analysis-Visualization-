import sqlite3
import pandas as pd
from pathlib import Path


BASE = Path(__file__).resolve().parent
CSV = BASE / "sample_data.csv"
DB = BASE / "sales.db"


# Read sample CSV
df = pd.read_csv(CSV, parse_dates=['order_date'])


# Normalize column names
df.columns = [c.strip() for c in df.columns]


# Save to sqlite
con = sqlite3.connect(DB)


df.to_sql('sales', con, if_exists='replace', index=False)
con.close()
print('Database initialized at', DB)