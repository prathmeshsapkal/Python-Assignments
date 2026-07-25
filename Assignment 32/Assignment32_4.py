# 4. Write a program which copies all .txt files
# from one directory to another after every 10 minutes.

import os
import shutil
import schedule
import time

def CopyFiles(Source, Destination):

    if(not os.path.isdir(Source)):
        print("Invalid Source Directory")
        return

    if(not os.path.isdir(Destination)):
        print("Invalid Destination Directory")
        return

    LogFile = open("CopyLog.txt","a")

    for FolderName, SubFolders, Files in os.walk(Source):

        for File in Files:

            if(File.endswith(".txt")):

                SourceFile = os.path.join(FolderName, File)

                try:
                    shutil.copy2(SourceFile, Destination)

                    LogFile.write(SourceFile + " Copied Successfully\n")

                    print(File,"Copied")

                except:
                    LogFile.write(SourceFile + " Copy Failed\n")

    LogFile.close()

def main():

    print("--------------------------------")
    print("Marvellous Automation Script")
    print("--------------------------------")

    Source = input("Enter Source Directory : ")
    Destination = input("Enter Destination Directory : ")

    schedule.every(10).minutes.do(CopyFiles, Source, Destination)

    CopyFiles(Source, Destination)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__=="__main__":
    main()