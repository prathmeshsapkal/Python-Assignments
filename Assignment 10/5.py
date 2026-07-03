# 5. Write a program which accepts one number
# and prints all odd numbers till that number.

def DisplayOdd(No):
    for i in range(1, No + 1, 2):
        print(i, end=" ")

def main():
    Value = int(input("Enter a number : "))

    DisplayOdd(Value)

if __name__ == "__main__":
    main()