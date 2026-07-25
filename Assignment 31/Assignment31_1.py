# 1. Write a program which accepts a message and time interval
# from the user and displays that message after every specified interval.

import schedule
import time

def Display(Message):
    print(Message)

def main():

    print("----------------------------------------")
    print("Marvellous Automation Script Started")
    print("----------------------------------------")

    Msg = input("Enter message : ")
    Interval = int(input("Enter time interval (in seconds) : "))

    schedule.every(Interval).seconds.do(Display, Msg)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()