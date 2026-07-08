# 3. Design a Python application where multiple threads update
# a shared variable.
# Use a Lock to avoid race conditions.
# Each thread should increment the shared counter multiple times.
# Display the final value of the counter after all threads complete execution.

import threading

Counter = 0
Lock = threading.Lock()

def Increment():
    global Counter

    for i in range(1000):
        Lock.acquire()

        Counter = Counter + 1

        Lock.release()

def main():
    T1 = threading.Thread(target=Increment)
    T2 = threading.Thread(target=Increment)
    T3 = threading.Thread(target=Increment)

    T1.start()
    T2.start()
    T3.start()

    T1.join()
    T2.join()
    T3.join()

    print("Final value of counter is :", Counter)

if __name__ == "__main__":
    main()