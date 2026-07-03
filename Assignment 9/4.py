# 4. Write a program which accepts one number
# and prints cube of that number.

def Cube(No):
    return No * No * No

def main():
    Value = int(input("Enter a number : "))

    Ans = Cube(Value)
    print("Cube is :", Ans)

if __name__ == "__main__":
    main()