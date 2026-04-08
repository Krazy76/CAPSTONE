import sqlite3
import pandas as pd

conn = sqlite3.connect("data/database.db")

df = pd.read_sql("SELECT * FROM articles LIMIT 5", conn)
print(df)
