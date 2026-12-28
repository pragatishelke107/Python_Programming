#Create on module named as Arithmetic which contains 4 functions as Add() for addition, Sub() for subtraction, Mult() for multiplication and Div() for division. All functions accepts two parameters as number and perform the operation. Write on python program which call all the functions from Arithmetic module by accepting the parameters from user.

from Arithmetic_Module import *

def main():
    No1 = int(input("Enter first number : "))

    No2 = int(input("Enter second number : "))

    print("Addition is : ", Add(No1, No2))
    print("Substraction is : ", Sub(No1, No2))
    print("Multiplication is : ", Mult(No1, No2))
    print("Division is : ", Div(No1, No2))
     
if __name__ == "__main__":
    main()