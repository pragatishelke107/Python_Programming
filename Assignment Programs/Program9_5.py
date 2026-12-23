#5. Write a program which accepts one number and checks whether it is divisible by 3 and 5
#Input: 15
#Output: Divisible by 3 and 5

def CheckDivisibility(No):
    if(No % 3 == 0 and No % 5 == 0):
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

    

def main():

    No = int(input("Enter the number : "))
    Result = CheckDivisibility(No)

if __name__ == "__main__":
    main()