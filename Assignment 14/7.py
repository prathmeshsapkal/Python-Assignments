# 7. Write a lambda function which accepts one number
# and returns True if divisible by 5.

ChkDivisible = lambda No : No % 5 == 0

def main():
    Value = int(input("Enter a number : "))

    Result = ChkDivisible(Value)
    print(Result)

if __name__ == "__main__":
    main()