# 1. Write a program which accepts one number
# and prints multiplication table of that number.

def Table(No):
    for i in range(1, 11):
        print(No * i, end=" ")

def main():
    Value = int(input("Enter a number : "))

    Table(Value)

if __name__ == "__main__":
    main()