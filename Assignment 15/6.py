# 6. Write a lambda function using reduce() which accepts a list of numbers
# and returns the minimum element.

from functools import reduce

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    Result = reduce(lambda A, B: A if A < B else B, Data)

    print("Minimum element :", Result)

if __name__ == "__main__":
    main()