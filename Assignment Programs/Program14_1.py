#Write a lambda function which accepts one number and returns square of that number.

CalculateSqaure = lambda No : No ** 2

def main():
    No = int(input("Enter the number : "))
    
    Sqaure = CalculateSqaure(No)
    print("Square of",No,"is :",Sqaure)

if __name__ == "__main__":
    main()

