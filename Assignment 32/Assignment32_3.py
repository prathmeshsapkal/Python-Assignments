# 3. Read and display contents of a text file every minute.

import os
import schedule
import time

def DisplayFile(FileName):

    if(not os.path.exists(FileName)):
        print("File does not exist")
        return

    try:

        FileObj = open(FileName,"r")

        Data = FileObj.read()

        if(Data == ""):
            print("File is empty")
        else:
            print(Data)

        FileObj.close()

    except PermissionError:
        print("Permission Denied")

    except:
        print("Unable to open file")

def main():

    print("--------------------------------")
    print("Marvellous Automation Script")
    print("--------------------------------")

    Name = input("Enter file name : ")

    schedule.every(1).minutes.do(DisplayFile,Name)

    DisplayFile(Name)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__=="__main__":
    main()