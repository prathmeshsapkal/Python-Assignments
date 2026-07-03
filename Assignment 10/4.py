# 4. Write a program which accepts one number
# and prints all even numbers till that number.

def DisplayEven(No):
    for i in range(2, No + 1, 2):
        print(i, end=" ")

def main():
    Value = int(input("Enter a number : "))

    DisplayEven(Value)

if __name__ == "__main__":
    main()