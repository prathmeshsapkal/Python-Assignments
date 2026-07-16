# 4. Write a program that calculates
# 1^5 + 2^5 + 3^5 + ... + N^5
# for multiple values of N simultaneously using Pool.
# Measure total execution time.

from multiprocessing import Pool
import time

def PowerSum(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + (i ** 5)

    return Sum

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    Start = time.time()

    with Pool() as p:
        Result = p.map(PowerSum, Data)

    End = time.time()

    print("Result :", Result)
    print("Execution Time :", End - Start)

if __name__ == "__main__":
    main()