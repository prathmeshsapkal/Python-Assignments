# 3. For every number in the given list, count how many prime numbers
# exist between 1 and N using multiprocessing Pool.

from multiprocessing import Pool

def PrimeCount(No):
    Count = 0

    for i in range(2, No + 1):
        Flag = True

        for j in range(2, int(i ** 0.5) + 1):
            if i % j == 0:
                Flag = False
                break

        if Flag:
            Count = Count + 1

    return Count

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    with Pool() as p:
        Result = p.map(PrimeCount, Data)

    for i in range(len(Data)):
        print("Prime count between 1 and", Data[i], ":", Result[i])

if __name__ == "__main__":
    main()