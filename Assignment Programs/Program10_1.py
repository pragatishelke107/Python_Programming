#1. Write a program which accepts one number and prints multiplication table of that number.
#Input: 4
#Output: 4 8 12 16 20 24 28 32 36 40

def printTable(No):
    for i in range(1,11,1):
        print(No*i)

def main():

    No = int(input("Enter the number: "))
    print("Multiplication Table of",No,"is : ")
    Result = printTable(No)
    
    
if __name__ == "__main__":
    main()
