# 2. Write a program which accepts one number
# and prints count of digits in that number.

def CountDigits(No):
    Count = 0

    while No > 0:
        Count = Count + 1
        No = No // 10

    return Count

def main():
    Value = int(input("Enter a number : "))

    Result = CountDigits(Value)
    print("Count of digits is :", Result)

if __name__ == "__main__":
    main()