import sqlite3
import joblib
from datetime import datetime


def run_batch():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect("iris_batch.db")
    rows = conn.execute("""
        SELECT id, sepal_length, sepal_width, petal_length, petal_width
        FROM input_data
        WHERE id NOT IN (SELECT id FROM predictions)
    """).fetchall()

    if not rows:
        print(f"[{now}] no new rows, skipping")
        conn.close()
        return

    artifact = joblib.load("../model.joblib")
    model = artifact["iriska"]
    target_names = artifact["target_names"]

    x = [row[1:] for row in rows]
    class_ids = model.predict(x)
    names = [str(target_names[int(c)]) for c in class_ids]

    data = [(row[0], name, now) for row, name in zip(rows, names)]
    conn.executemany(
        "INSERT INTO predictions (id, prediction, prediction_timestamp) VALUES (?, ?, ?)",
        data,
    )
    conn.commit()
    conn.close()

    print(f"[{now}] saved: {len(data)}")


if __name__ == "__main__":
    run_batch()