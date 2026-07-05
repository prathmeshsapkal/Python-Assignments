# 8. Write a lambda function using filter() which accepts a list of numbers
# and returns a list of numbers divisible by both 3 and 5.

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    Result = list(filter(lambda No: No % 3 == 0 and No % 5 == 0, Data))

    print("Numbers :", Result)

if __name__ == "__main__":
    main()