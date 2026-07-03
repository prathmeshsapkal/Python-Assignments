# 1. Write a program which accepts one character
# and checks whether it is vowel or consonant.

def ChkVowel(Ch):
    if Ch == 'a' or Ch == 'e' or Ch == 'i' or Ch == 'o' or Ch == 'u' or \
       Ch == 'A' or Ch == 'E' or Ch == 'I' or Ch == 'O' or Ch == 'U':
        print("Vowel")
    else:
        print("Consonant")

def main():
    Value = input("Enter a character : ")

    ChkVowel(Value)

if __name__ == "__main__":
    main()