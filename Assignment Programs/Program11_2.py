#2.Write a program which accepts one number and prints count of digits in that number.
#Input: 7521
#Output: 4


def CountDigits(No):
    Count = 0
    while(No > 0):
        Count = Count + 1
        No = No // 10
    return Count

def main():
    No = int(input("Enter the number : "))
    Result = CountDigits(No)
    print("Count of Digits in Number is : ",Result)

if __name__ == "__main__":
    main()

 