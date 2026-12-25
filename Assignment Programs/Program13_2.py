#Write a program which accepts radius of circle and prints area of circle.

def CalculateArea(Radius):
    return Radius ** 2

def main():
    Radius = float(input("Enter the radius of Circle: "))

    Area = CalculateArea(Radius)

    print("Area of Circle : ",Area)

if __name__ == "__main__":
    main()