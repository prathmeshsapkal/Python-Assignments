# 5. Write a program which accepts a directory name
# and counts the number of files after every 5 minutes.
# Store the result in DirectoryCountLog.txt.

import os
import schedule
import time
from datetime import datetime

def CountFiles(Path):

    if not os.path.isdir(Path):
        print("Invalid Directory")
        return

    Count = 0

    for FolderName, SubFolders, Files in os.walk(Path):
        Count = Count + len(Files)

    FileObj = open("DirectoryCountLog.txt", "a")

    FileObj.write("----------------------------------------\n")
    FileObj.write("Directory : " + Path + "\n")
    FileObj.write("Number of Files : " + str(Count) + "\n")
    FileObj.write("Date : " + str(datetime.now()) + "\n")
    FileObj.write("----------------------------------------\n\n")

    FileObj.close()

    print("Information stored successfully.")

def main():

    print("----------------------------------------")
    print("Marvellous Automation Script Started")
    print("----------------------------------------")

    Directory = input("Enter directory name : ")

    schedule.every(5).minutes.do(CountFiles, Directory)

    CountFiles(Directory)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()