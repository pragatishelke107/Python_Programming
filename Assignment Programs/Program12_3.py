#3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def Calculate(No1, No2):
    print("Addition is : ",No1 + No2)
    print("Substraction is : ",No1 - No2)
    print("Multiplication is : ",No1 * No2)
    if(No2 != 0):
        print("Division is : ",No1 / No2)
    else:
        print("Can't divided by zero")

    

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Calculate(No1, No2)

if __name__ == "__main__":
    main()