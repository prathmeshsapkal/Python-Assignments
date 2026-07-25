# 6. Write a program which schedules the following:
# Monday 9:00 AM    -> Start your weekly goals
# Wednesday 5:00 PM -> Review your weekly progress
# Friday 6:00 PM    -> Weekly work completed

import schedule
import time

def MondayTask():
    print("Start your weekly goals")

def WednesdayTask():
    print("Review your weekly progress")

def FridayTask():
    print("Weekly work completed")

def main():

    print("----------------------------------------")
    print("Marvellous Automation Script Started")
    print("----------------------------------------")

    schedule.every().monday.at("09:00").do(MondayTask)
    schedule.every().wednesday.at("17:00").do(WednesdayTask)
    schedule.every().friday.at("18:00").do(FridayTask)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()