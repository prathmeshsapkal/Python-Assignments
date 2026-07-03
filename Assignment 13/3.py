# 3. Write a program which accepts one number
# and checks whether it is perfect number or not.

def ChkPerfect(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No:
        return True
    else:
        return False

def main():
    Value = int(input("Enter a number : "))

    Result = ChkPerfect(Value)

    if Result == True:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()