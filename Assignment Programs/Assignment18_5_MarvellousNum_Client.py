#Write a program which accept N numbers from user and store it into List. Return addition of all prime numbers from that List. Main python file accepts N numbers from user and pass each number to ChkPrime() function which is part of our user defined module named as MarvellousNum. Name of the function from main python file should be ListPrime().
#Input : Number of elements : 11
#Input Elements : 13 5 45 7 4 56 10 34 2 5 8
#Output : 54 (13 + 5 + 7 +2 + 5)

from Assignment18_5_MarvellousNum import *

def ListPrime(Data):
    Sum = 0

    for No in Data:
        if(ChkPrime(No)):
            Sum = Sum + No

    return Sum

def main():
    Data = []

    No = int(input("Enter the number of elements you want to print : "))

    for i in range(No):
        Elements = int(input("Enter the elements : "))
        Data.append(Elements)

    print("Input Data : ",Data)

    Result = ListPrime(Data)
    print("Addition of prime numbers : ",Result)

if __name__ == "__main__":
    main()