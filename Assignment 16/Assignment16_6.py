# 6. Write a program which accept number from user and check
# whether that number is positive or negative or zero.

def ChkNumber(No):
    if No > 0:
        print("Positive Number")
    elif No < 0:
        print("Negative Number")
    else:
        print("Zero")

def main():
    Value = int(input("Enter a number : "))

    ChkNumber(Value)

if __name__ == "__main__":
    main()