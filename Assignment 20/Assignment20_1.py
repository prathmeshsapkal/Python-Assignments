# 1. Design a Python application that creates two separate threads
# named Even and Odd.
# The Even thread should display the first 10 even numbers.
# The Odd thread should display the first 10 odd numbers.

import threading

def DisplayEven():
    for i in range(1, 11):
        print(i * 2)

def DisplayOdd():
    for i in range(1, 11):
        print((i * 2) - 1)

def main():
    Even = threading.Thread(target=DisplayEven, name="Even")
    Odd = threading.Thread(target=DisplayOdd, name="Odd")

    Even.start()
    Odd.start()

    Even.join()
    Odd.join()

if __name__ == "__main__":
    main()