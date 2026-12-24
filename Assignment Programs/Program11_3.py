#3. Write a program which accepts one number and prints sum of digits.
#Input: 123
#Output: 6


def SumDigits(No):
    Sum = 0
    while(No > 0):
        Remainder = No % 10
        Sum = Sum + Remainder
        No = No // 10
    return Sum

def main():

    No = int(input("Enter the number : "))
    Result = SumDigits(No)
    print("Sum of Digits : ",Result)

if __name__ == "__main__":
    main()

