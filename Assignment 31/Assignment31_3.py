# 3. Write a program which scans the specified directory after every
# one minute and displays:
# Directory name
# Number of files
# Number of subdirectories
# Date and time of scanning

import os
import schedule
import time
from datetime import datetime

def DirectoryInfo(Path):

    if not os.path.isdir(Path):
        print("Invalid Directory")
        return

    FileCount = 0
    FolderCount = 0

    for FolderName, SubFolders, Files in os.walk(Path):
        FolderCount += len(SubFolders)
        FileCount += len(Files)

    print("----------------------------------------")
    print("Directory :", Path)
    print("Files :", FileCount)
    print("Subdirectories :", FolderCount)
    print("Scan Time :", datetime.now())
    print("----------------------------------------")

def main():

    print("----------------------------------------")
    print("Marvellous Automation Script Started")
    print("----------------------------------------")

    Directory = input("Enter directory name : ")

    schedule.every(1).minutes.do(DirectoryInfo, Directory)

    DirectoryInfo(Directory)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()