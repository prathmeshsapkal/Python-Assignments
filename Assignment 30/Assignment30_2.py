# 2. Write a program which displays the current date
# and time after every 1 minute.

import schedule
import time
from datetime import datetime

def DisplayTime():
    print("Current Date and Time :", datetime.now())

def main():

    print("Marvellous Automation Script Started")

    schedule.every(1).minutes.do(DisplayTime)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()