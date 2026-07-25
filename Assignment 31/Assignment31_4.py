# 4. Write a program which creates a new log file
# every 10 minutes. The filename should contain
# the current date and time.

import schedule
import time
from datetime import datetime

def CreateLog():

    FileName = datetime.now().strftime("%Y%m%d_%H%M%S") + ".log"

    FileObj = open(FileName, "w")

    FileObj.write("Log File Created at : ")
    FileObj.write(str(datetime.now()))

    FileObj.close()

    print("Log file created :", FileName)

def main():

    print("----------------------------------------")
    print("Marvellous Automation Script Started")
    print("----------------------------------------")

    schedule.every(10).minutes.do(CreateLog)

    CreateLog()

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()