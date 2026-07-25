# 5. Write a program which accepts a file name and one string
# from the user and returns the frequency of that string in the file.

import os

def CountFrequency(FileName, Word):
    if os.path.exists(FileName):

        FileObj = open(FileName, "r")

        Data = FileObj.read()

        FileObj.close()

        Words = Data.split()

        Count = 0

        for Value in Words:
            if Value == Word:
                Count = Count + 1

        return Count

    else:
        return -1

def main():
    Name = input("Enter file name : ")
    Word = input("Enter word : ")

    Result = CountFrequency(Name, Word)

    if Result == -1:
        print("File does not exist.")
    else:
        print("Frequency is :", Result)

if __name__ == "__main__":
    main()