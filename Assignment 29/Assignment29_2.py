# 2. Write a program which accepts a file name from the user,
# opens that file and displays the entire contents on the console.

import os

def DisplayFile(FileName):
    if os.path.exists(FileName):
        FileObj = open(FileName, "r")

        Data = FileObj.read()

        print(Data)

        FileObj.close()
    else:
        print("File does not exist.")

def main():
    Name = input("Enter file name : ")

    DisplayFile(Name)

if __name__ == "__main__":
    main()