# 4. Write a program which accepts two file names from the user.
# Copy all contents from the first file into the second file.

def CopyFile(Source, Destination):
    SourceObj = open(Source, "r")

    Data = SourceObj.read()

    SourceObj.close()

    DestinationObj = open(Destination, "w")

    DestinationObj.write(Data)

    DestinationObj.close()

def main():
    Source = input("Enter source file name : ")
    Destination = input("Enter destination file name : ")

    CopyFile(Source, Destination)

    print("Contents copied successfully.")

if __name__ == "__main__":
    main()