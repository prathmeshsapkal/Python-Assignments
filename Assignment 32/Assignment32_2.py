# 2. Monitor the size of a specified file every 30 seconds.

import os
import schedule
import time
from datetime import datetime

def MonitorFile(FileName):

    FileObj = open("FileSizeLog.txt","a")

    if(os.path.exists(FileName)):

        Size = os.path.getsize(FileName)

        FileObj.write("--------------------------------\n")
        FileObj.write("File : "+FileName+"\n")
        FileObj.write("Size : "+str(Size)+" Bytes\n")
        FileObj.write("Time : "+str(datetime.now())+"\n\n")

        print("File Size :",Size,"Bytes")

    else:
        print("File does not exist")

    FileObj.close()

def main():

    print("--------------------------------")
    print("Marvellous Automation Script")
    print("--------------------------------")

    Name = input("Enter file name : ")

    schedule.every(30).seconds.do(MonitorFile,Name)

    MonitorFile(Name)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__=="__main__":
    main()