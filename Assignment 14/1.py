# 1. Write a lambda function which accepts one number
# and returns square of that number.

Square = lambda No : No * No

def main():
    Value = int(input("Enter a number : "))

    Result = Square(Value)
    print("Square is :", Result)

if __name__ == "__main__":
    main()