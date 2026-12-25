#Write a lambda function which accepts one number and returns cube of that number.

CalculateCube = lambda No : No ** 3

def main():
    No = int(input("Enter the number : "))
    
    Cube = CalculateCube(No)
    print("Cube of",No,"is :",Cube)

if __name__ == "__main__":
    main()

