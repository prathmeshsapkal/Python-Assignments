# 3. Write a program which contains filter(), map() and reduce() in it.
# Filter numbers greater than or equal to 70 and less than or equal to 90.
# Map function increases each number by 10.
# Reduce function returns product of all numbers.

from functools import reduce

def main():
    Size = int(input("Enter number of elements : "))

    Data = []

    print("Enter the elements :")

    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    FData = list(filter(lambda No: No >= 70 and No <= 90, Data))
    print("List after filter :", FData)

    MData = list(map(lambda No: No + 10, FData))
    print("List after map :", MData)

    Result = reduce(lambda No1, No2: No1 * No2, MData)
    print("Output of reduce :", Result)

if __name__ == "__main__":
    main()