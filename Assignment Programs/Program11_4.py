#4. Write a program which accepts one number and prints reverse of that number.
#Input: 123
#Output: 321

def PrintReverse(No):
    Reverse = 0

    while(No > 0):
        Remainder = No % 10 
        Reverse = (Reverse * 10) + Remainder 
        No = No // 10
    return Reverse



def main():
    No = int(input("Enter the number : "))
    Result = PrintReverse(No)
    print("Reverse number is :",Result)

if __name__ == "__main__":
    main() 
