#4. Write a program which accepts one number and prints cube of that number.

def PrintCube(No):
    Square = No * No * No
    return Square

def main():

    No = int(input("Enter the number : "))
    Result = PrintCube(No)
    print("Cube of",No,"is",Result)

if __name__ == "__main__":
    main()