# 5. Write a program which deletes all empty files
# from a specified directory after every hour.

import os
import schedule
import time

def DeleteEmptyFiles(Directory):

    if(not os.path.isdir(Directory)):
        print("Invalid Directory")
        return

    LogFile = open("DeleteLog.txt","a")

    for FolderName, SubFolders, Files in os.walk(Directory):

        for File in Files:

            FilePath = os.path.join(FolderName, File)

            try:

                if(os.path.getsize(FilePath) == 0):

                    os.remove(FilePath)

                    LogFile.write(FilePath + " Deleted\n")

                    print(File,"Deleted")

            except PermissionError:

                LogFile.write(FilePath + " Permission Denied\n")

            except:

                LogFile.write(FilePath + " Error\n")

    LogFile.close()

def main():

    print("--------------------------------")
    print("Marvellous Automation Script")
    print("--------------------------------")

    Directory = input("Enter Directory Name : ")

    schedule.every(1).hours.do(DeleteEmptyFiles, Directory)

    DeleteEmptyFiles(Directory)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__=="__main__":
    main()