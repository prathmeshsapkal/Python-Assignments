# 4. Write a lambda function using reduce() which accepts a list of numbers
# and returns the addition of all elements.

from functools import reduce

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    Result = reduce(lambda A, B: A + B, Data)

    print("Addition :", Result)

if __name__ == "__main__":
    main()