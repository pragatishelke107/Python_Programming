#Write a program which accepts length and width of rectangle and prints area.

def CalculateArea(Length, Width):
    return Length * Width

def main():
    Length = float(input("Enter the length of Rectangle: "))
    Width = float(input("Enter the width of Rectangle: "))

    Area = CalculateArea(Length, Width)

    print("Area of Rectangle : ",Area)

if __name__ == "__main__":
    main()