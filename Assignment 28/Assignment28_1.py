# 1. Write a program which accepts a file name from the user
# and counts how many lines are present in the file.

def CountLines(FileName):
    FileObj = open(FileName, "r")

    Count = 0

    for Line in FileObj:
        Count = Count + 1

    FileObj.close()

    return Count

def main():
    Name = input("Enter file name : ")

    Result = CountLines(Name)

    print("Total number of lines :", Result)

if __name__ == "__main__":
    main()