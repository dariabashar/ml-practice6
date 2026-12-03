import time
import schedule
from batch_predict import run_batch

schedule.every(5).minutes.do(run_batch)

print("scheduler started")
run_batch()

while True:
    schedule.run_pending()
    time.sleep(1)