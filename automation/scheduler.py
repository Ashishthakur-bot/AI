import schedule
import time

def run_scheduler(task):
    schedule.every().day.at("09:00").do(task)

    while True:
        schedule.run_pending()
        time.sleep(1)