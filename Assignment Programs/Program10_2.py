#2. Write a program which accepts one number and prints sum of first N natural numbers.
#Input: 5
#Output: 15

def CalculateNaturalSum(No):
    Sum = 0
    for i in range(1, No+1, 1):
        Sum = Sum + i
    return Sum
def main():
    No = int(input("Enter the number : "))

    Result = CalculateNaturalSum(No)

    print(Result)

if __name__ == "__main__":
    main()