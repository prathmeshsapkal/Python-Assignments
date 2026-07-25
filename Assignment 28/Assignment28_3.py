# 3. Write a program which accepts a file name from the user
# and displays the contents of the file line by line.

def DisplayFile(FileName):
    FileObj = open(FileName, "r")

    for Line in FileObj:
        print(Line, end="")

    FileObj.close()

def main():
    Name = input("Enter file name : ")

    DisplayFile(Name)

if __name__ == "__main__":
    main()