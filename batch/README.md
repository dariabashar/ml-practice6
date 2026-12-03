# Practice 7: Batch Prediction Pipeline

A batch pipeline that reads data from a SQLite database, generates predictions with the model from practice 6 (Iris classifier), and writes the results back to the database. It runs automatically every 5 minutes.

## How it works

`input_data` -> `batch_predict.py` -> `predictions`

1. Read only the new rows from `input_data` (rows with no prediction yet).
2. Load `model.joblib` and predict the Iris species.
3. Write the prediction and its timestamp to `predictions`.
4. `scheduler.py` repeats this every 5 minutes.

Repeated runs do not create duplicates, because only rows with
`id NOT IN (SELECT id FROM predictions)` are processed.

## Tables

`input_data`: id, sepal_length, sepal_width, petal_length, petal_width

`predictions`: id, prediction, prediction_timestamp

## How to run

```bash
cd batch
python -m pip install -r ../requirements.txt
python init_db.py          # create tables and load 30 flowers
python batch_predict.py    # one batch run
python scheduler.py        # run every 5 minutes (Ctrl+C to stop)
```

## Screenshots

First and second run (30 rows, then no new rows):

![runs](screenshots/1_batch_runs.png)

Result: input data joined with predictions:

![join](screenshots/2_join.png)

New rows are picked up, old ones are not recalculated:

![new data](screenshots/3_new_data.png)

Scheduler running:

![scheduler](screenshots/4_scheduler.png)