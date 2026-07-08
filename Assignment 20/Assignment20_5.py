# 5. Design a Python application that creates two threads named
# Thread1 and Thread2.
# Thread1 should display numbers from 1 to 50.
# Thread2 should display numbers from 50 to 1 in reverse order.
# Thread2 should start execution only after Thread1 has completed.

import threading

def DisplayForward():
    for i in range(1, 51):
        print(i, end=" ")

def DisplayReverse():
    for i in range(50, 0, -1):
        print(i, end=" ")

def main():
    Thread1 = threading.Thread(target=DisplayForward, name="Thread1")
    Thread2 = threading.Thread(target=DisplayReverse, name="Thread2")

    Thread1.start()
    Thread1.join()

    print()

    Thread2.start()
    Thread2.join()

if __name__ == "__main__":
    main()