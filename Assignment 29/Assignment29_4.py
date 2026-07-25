# 4. Write a program which accepts two file names
# through command line arguments and compares
# the contents of both files.

import sys
import os

def CompareFiles(File1, File2):
    if os.path.exists(File1) and os.path.exists(File2):

        Obj1 = open(File1, "r")
        Obj2 = open(File2, "r")

        Data1 = Obj1.read()
        Data2 = Obj2.read()

        Obj1.close()
        Obj2.close()

        if Data1 == Data2:
            print("Success")
        else:
            print("Failure")

    else:
        print("One or both files do not exist.")

def main():
    if len(sys.argv) != 3:
        print("Usage : python Assignment29_4.py File1 File2")
        return

    CompareFiles(sys.argv[1], sys.argv[2])

if __name__ == "__main__":
    main()