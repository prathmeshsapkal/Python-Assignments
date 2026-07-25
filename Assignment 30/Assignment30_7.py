# 7. Write a program which performs backup of a file every hour.
# Accept source file and destination directory from the user.
# Copy the file with current timestamp and maintain backup_log.txt.

import os
import shutil
import schedule
import time
from datetime import datetime

def BackupFile(SourceFile, Destination):

    if not os.path.exists(SourceFile):
        print("Source file does not exist.")
        return

    if not os.path.exists(Destination):
        print("Destination directory does not exist.")
        return

    TimeStamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    FileName = os.path.basename(SourceFile)

    Name, Extension = os.path.splitext(FileName)

    BackupFileName = Name + "_" + TimeStamp + Extension

    DestinationPath = os.path.join(Destination, BackupFileName)

    shutil.copy2(SourceFile, DestinationPath)

    LogFile = open("backup_log.txt", "a")

    LogFile.write("Backup Created : " + DestinationPath + "\n")

    LogFile.close()

    print("Backup created successfully.")

def main():

    print("----------------------------------------")
    print("Marvellous Automation Script Started")
    print("----------------------------------------")

    Source = input("Enter source file : ")
    Destination = input("Enter destination directory : ")

    schedule.every(1).hours.do(BackupFile, Source, Destination)

    BackupFile(Source, Destination)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()