# 2. Write a program which contains one function named as
# DisplayMessage(). Schedule that function after every 5 seconds.

import schedule
import time

def DisplayMessage(Message):
    print(Message)

def main():

    print("----------------------------------------")
    print("Marvellous Automation Script Started")
    print("----------------------------------------")

    Msg = input("Enter message : ")

    schedule.every(5).seconds.do(DisplayMessage, Msg)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()