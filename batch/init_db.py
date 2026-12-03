from sklearn.datasets import load_iris
import sqlite3

conn = sqlite3.connect("iris_batch.db")

conn.execute("""
    CREATE TABLE IF NOT EXISTS input_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sepal_length REAL,
        sepal_width REAL,
        petal_length REAL,
        petal_width REAL
    )
""")

conn.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY,
        prediction TEXT,
        prediction_timestamp TEXT
    )
""")

iris = load_iris()
rows = iris.data[::5].tolist()
conn.executemany(
    "INSERT INTO input_data (sepal_length, sepal_width, petal_length, petal_width) VALUES (?, ?, ?, ?)",
    rows,
)
conn.commit()
conn.close()
print("done")