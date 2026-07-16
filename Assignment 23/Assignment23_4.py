# 4. Write a program that counts how many odd numbers
# exist between 1 and N using Pool.map().

from multiprocessing import Pool
import os

def OddCount(No):
    Count = (No + 1) // 2

    return (os.getpid(), No, Count)

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    with Pool() as p:
        Result = p.map(OddCount, Data)

    for PID, No, Count in Result:
        print("Process ID :", PID)
        print("Input Number :", No)
        print("Odd Number Count :", Count)
        print()

if __name__ == "__main__":
    main()