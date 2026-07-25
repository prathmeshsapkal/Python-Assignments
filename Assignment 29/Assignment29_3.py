# 3. Write a program which accepts an existing file name
# through command line arguments, creates Demo.txt,
# and copies all contents into Demo.txt.

import sys
import os

def CopyFile(Source, Destination):
    if os.path.exists(Source):
        SourceObj = open(Source, "r")

        Data = SourceObj.read()

        SourceObj.close()

        DestinationObj = open(Destination, "w")

        DestinationObj.write(Data)

        DestinationObj.close()

        print("Contents copied successfully.")
    else:
        print("Source file does not exist.")

def main():
    if len(sys.argv) != 2:
        print("Usage : python Assignment29_3.py SourceFile")
        return

    CopyFile(sys.argv[1], "Demo.txt")

if __name__ == "__main__":
    main()