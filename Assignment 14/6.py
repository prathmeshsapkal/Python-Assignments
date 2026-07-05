# 6. Write a lambda function which accepts one number
# and returns True if number is odd otherwise False.

ChkOdd = lambda No : No % 2 != 0

def main():
    Value = int(input("Enter a number : "))

    Result = ChkOdd(Value)
    print(Result)

if __name__ == "__main__":
    main()