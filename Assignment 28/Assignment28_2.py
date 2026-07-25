# 2. Write a program which accepts a file name from the user
# and counts the total number of words in that file.

def CountWords(FileName):
    FileObj = open(FileName, "r")

    Count = 0

    for Line in FileObj:
        Words = Line.split()
        Count = Count + len(Words)

    FileObj.close()

    return Count

def main():
    Name = input("Enter file name : ")

    Result = CountWords(Name)

    print("Total number of words :", Result)

if __name__ == "__main__":
    main()