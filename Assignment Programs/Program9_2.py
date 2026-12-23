#2. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.


def  ChkGreater(No1, No2):
    if(No1 > No2):
        print(No1,"is Greater: ")
    elif(No2 > No1):
        print(No2,"is Greater")
    else:
        print("Both numbers are equal")

    
def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    ChkGreater(No1, No2)

if __name__ == "__main__":
    main()