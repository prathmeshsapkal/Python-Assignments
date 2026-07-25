# 5. Write a program which appends the current date and time
# into Marvellous.txt after every 5 minutes.

import schedule
import time
from datetime import datetime

def WriteLog():

    FileObj = open("Marvellous.txt","a")

    FileObj.write(str(datetime.now())+"\n")

    FileObj.close()

    print("Log Updated")

def main():

    print("Marvellous Automation Script Started")

    schedule.every(5).minutes.do(WriteLog)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()