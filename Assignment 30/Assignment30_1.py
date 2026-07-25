# 1. Write a program which displays "Jay Ganesh..."
# after every 2 seconds.

import schedule
import time

def Display():
    print("Jay Ganesh...")

def main():

    print("Marvellous Automation Script Started")

    schedule.every(2).seconds.do(Display)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()