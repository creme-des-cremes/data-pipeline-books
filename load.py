import sqlite3
import pandas as pd

def load_books(file_path="data/clean_books.csv", db_path="data/books.db"):
    df = pd.read_csv(file_path)
    conn = sqlite3.connect(db_path)
    df.to_sql("books", conn, if_exists="replace", index=False)
    conn.close()
    print(f"Données chargées dans la base : {db_path}")

if __name__ == "__main__":
    load_books()
