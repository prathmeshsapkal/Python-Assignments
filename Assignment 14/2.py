# 2. Write a lambda function which accepts one number
# and returns cube of that number.

Cube = lambda No : No * No * No

def main():
    Value = int(input("Enter a number : "))

    Result = Cube(Value)
    print("Cube is :", Result)

if __name__ == "__main__":
    main()