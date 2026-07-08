# 6. Write a program which accept one number
# and display below pattern.

def DisplayPattern(No):
    for i in range(No):
        for j in range(No - i):
            print("*", end=" ")

        print()

def main():
    Value = int(input("Enter a number : "))

    DisplayPattern(Value)

if __name__ == "__main__":
    main()