# 9. Write a program which display first 10 even numbers on screen.

def DisplayEven():
    for i in range(1, 11):
        print(i * 2, end=" ")

def main():
    DisplayEven()

if __name__ == "__main__":
    main()