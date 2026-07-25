# 4. Write a program which displays "Namaskar..."
# every day at 9:00 AM.

import schedule
import time

def Display():
    print("Namaskar...")

def main():

    print("Marvellous Automation Script Started")

    schedule.every().day.at("09:00").do(Display)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()