# 4. Write a program which accepts one number
# and prints binary equivalent.

def Binary(No):
    print(bin(No)[2:])

def main():
    Value = int(input("Enter a number : "))

    Binary(Value)

if __name__ == "__main__":
    main()