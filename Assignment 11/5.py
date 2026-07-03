# 5. Write a program which accepts one number
# and checks whether it is palindrome or not.

def ChkPalindrome(No):
    Temp = No
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    if Temp == Rev:
        return True
    else:
        return False

def main():
    Value = int(input("Enter a number : "))

    Result = ChkPalindrome(Value)

    if Result == True:
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()