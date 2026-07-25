# 6. Write a program which displays
# "Lunch Time!" at 1:00 PM and
# "Wrap up work" at 6:00 PM every day.

import schedule
import time

def Lunch():
    print("Lunch Time!")

def WrapUp():
    print("Wrap up work")

def main():

    print("Marvellous Automation Script Started")

    schedule.every().day.at("13:00").do(Lunch)
    schedule.every().day.at("18:00").do(WrapUp)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()