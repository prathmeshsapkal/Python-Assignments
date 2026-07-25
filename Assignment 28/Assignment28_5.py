# 5. Write a program which accepts a file name and a word
# from the user and checks whether that word is present
# in the file or not.

def SearchWord(FileName, Word):
    FileObj = open(FileName, "r")

    Data = FileObj.read()

    FileObj.close()

    if Word in Data:
        return True
    else:
        return False

def main():
    Name = input("Enter file name : ")
    Word = input("Enter word to search : ")

    Result = SearchWord(Name, Word)

    if Result == True:
        print("Word found in file.")
    else:
        print("Word not found in file.")

if __name__ == "__main__":
    main()