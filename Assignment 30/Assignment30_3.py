# 3. Write a program which displays
# "Coding Kar..!"
# after every 30 minutes.

import schedule
import time

def Display():
    print("Coding Kar..!")

def main():

    print("Marvellous Automation Script Started")

    schedule.every(30).minutes.do(Display)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()