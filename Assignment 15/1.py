# 1. Write a lambda function using map() which accepts a list of numbers
# and returns a list of squares of each number.

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    Result = list(map(lambda No: No * No, Data))

    print("Squares :", Result)

if __name__ == "__main__":
    main()