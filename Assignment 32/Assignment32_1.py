# 1. Create a new text file every minute.
# The filename should contain current timestamp.

import schedule
import time
from datetime import datetime

def CreateFile():

    TimeStamp = datetime.now().strftime("%d_%m_%Y_%H_%M_%S")

    FileName = "File_" + TimeStamp + ".txt"

    FileObj = open(FileName,"w")

    FileObj.write("Filename : "+FileName+"\n")
    FileObj.write("Creation Date : "+datetime.now().strftime("%d-%m-%Y")+"\n")
    FileObj.write("Creation Time : "+datetime.now().strftime("%H:%M:%S"))

    FileObj.close()

    print(FileName,"created successfully.")

def main():

    print("--------------------------------")
    print("Marvellous Automation Script")
    print("--------------------------------")

    schedule.every(1).minutes.do(CreateFile)

    CreateFile()

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__=="__main__":
    main()