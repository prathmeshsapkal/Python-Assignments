# 3. Write a program which accepts one number
# and prints square of that number.

def Square(No):
    return No * No

def main():
    Value = int(input("Enter a number : "))

    Ans = Square(Value)
    print("Square is :", Ans)

if __name__ == "__main__":
    main()