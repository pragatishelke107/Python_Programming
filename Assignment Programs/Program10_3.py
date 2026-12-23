#3. Write a program which accepts one number and prints factorial of that number.
#Input: 5
#Output: 120


def CalculateFactorial(No):
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    print("Factorial is:", Fact)


def main():
    No = int(input("Enter a number: "))

    if No < 0:
        print("Factorial is not defined for negative numbers.")
    else:
        CalculateFactorial(No)


if __name__ == "__main__":
    main()
