#3. Write a program which accepts one number and prints square of that number.
#Input: 5
#Output: 25

def PrintSquare(No):
    Square = No * No
    return Square

def main():

    No = int(input("Enter the number : "))
    Result = PrintSquare(No)
    print("Square of",No,"is",Result)

if __name__ == "__main__":
    main()