# 4. Write a program which accepts one number
# and prints reverse of that number.

def Reverse(No):
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    return Rev

def main():
    Value = int(input("Enter a number : "))

    Result = Reverse(Value)
    print("Reverse number is :", Result)

if __name__ == "__main__":
    main()