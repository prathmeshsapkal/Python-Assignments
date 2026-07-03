# 2. Write a program which accepts one number
# and prints sum of first N natural numbers.

def Sum(No):
    Ans = 0

    for i in range(1, No + 1):
        Ans = Ans + i

    return Ans

def main():
    Value = int(input("Enter a number : "))

    Result = Sum(Value)
    print("Sum is :", Result)

if __name__ == "__main__":
    main()