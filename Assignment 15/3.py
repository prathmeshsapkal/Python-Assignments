# 3. Write a lambda function using filter() which accepts a list of numbers
# and returns a list of odd numbers.

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    Result = list(filter(lambda No: No % 2 != 0, Data))

    print("Odd numbers :", Result)

if __name__ == "__main__":
    main()