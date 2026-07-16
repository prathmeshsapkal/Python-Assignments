# 1. Write a Python program using multiprocessing.Pool to calculate
# the sum of all even numbers from 1 to N.

from multiprocessing import Pool
import os

def EvenSum(No):
    Sum = 0

    for i in range(2, No + 1, 2):
        Sum = Sum + i

    return (os.getpid(), No, Sum)

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    with Pool() as p:
        Result = p.map(EvenSum, Data)

    for PID, No, Sum in Result:
        print("Process ID :", PID)
        print("Input Number :", No)
        print("Sum of Even Numbers :", Sum)
        print()

if __name__ == "__main__":
    main()