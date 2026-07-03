# 2. Write a program which accepts radius of circle
# and prints area of circle.

def AreaCircle(Radius):
    PI = 3.14
    return PI * Radius * Radius

def main():
    Radius = float(input("Enter radius : "))

    Result = AreaCircle(Radius)
    print("Area of circle is :", Result)

if __name__ == "__main__":
    main()