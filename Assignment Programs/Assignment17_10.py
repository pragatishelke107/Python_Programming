#Write a program which accept number from user and return addition of digits in that number.
#Input : 5187934 Output : 37

def AddDigits(No):
    Sum = 0
    while(No>0):
        Remainder = No % 10
        Sum = Sum + Remainder
        No = No // 10
    return Sum

def main():
    No = int(input("Enter the number : "))

    Result = AddDigits(No)
    print(Result)

if __name__ == "__main__":
    main()
