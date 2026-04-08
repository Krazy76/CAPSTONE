import pandas as pd
import sqlite3

INPUT_FILE = "data/processed/labeled_data.csv"
DB_FILE = "data/database.db"

def connect_db():
    conn = sqlite3.connect(DB_FILE)
    return conn

def create_table(conn):
    query = """
    CREATE TABLE IF NOT EXISTS articles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        text TEXT,
        source TEXT,
        publishedAt TEXT,
        is_financial INTEGER,
        macro TEXT,
        industry TEXT,
        entity TEXT
    );
    """
    conn.execute(query)
    conn.commit()

def load_data(conn, df):
    # FIX: use INSERT instead of df.to_sql() so the CREATE TABLE schema is respected
    # (id AUTOINCREMENT, correct column types). df.to_sql with if_exists="replace"
    # was overwriting the table and ignoring the schema defined in create_table().
    cursor = conn.cursor()
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO articles (title, text, source, publishedAt, is_financial, macro, industry, entity)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            row.get("title"),
            row.get("text"),
            row.get("source"),
            row.get("publishedAt"),
            row.get("is_financial"),
            row.get("macro"),
            row.get("industry"),
            row.get("entity")
        ))
    conn.commit()
    print(f"Loaded {len(df)} rows into the database.")

def run_load():
    df = pd.read_csv(INPUT_FILE)

    conn = connect_db()
    create_table(conn)
    load_data(conn, df)

    conn.close()
    print("Database connection closed.")

if __name__ == "__main__":
    run_load()