# 5. Write a program that calculates factorials of multiple numbers
# simultaneously using multiprocessing.Pool.

from multiprocessing import Pool
import math
import os

def Factorial(No):
    return (os.getpid(), No, math.factorial(No))

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    with Pool() as p:
        Result = p.map(Factorial, Data)

    for PID, No, Fact in Result:
        print("Process ID :", PID)
        print("Input Number :", No)
        print("Factorial :", Fact)
        print()

if __name__ == "__main__":
    main()