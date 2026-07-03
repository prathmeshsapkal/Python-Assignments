# 3. Write a program which accepts one number
# and prints sum of digits.

def SumDigits(No):
    Sum = 0

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum

def main():
    Value = int(input("Enter a number : "))

    Result = SumDigits(Value)
    print("Sum of digits is :", Result)

if __name__ == "__main__":
    main()