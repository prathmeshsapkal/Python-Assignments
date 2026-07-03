# 1. Write a program which accepts length and width
# of rectangle and prints area.

def AreaRectangle(Length, Width):
    return Length * Width

def main():
    Length = float(input("Enter length : "))
    Width = float(input("Enter width : "))

    Result = AreaRectangle(Length, Width)
    print("Area of rectangle is :", Result)

if __name__ == "__main__":
    main()