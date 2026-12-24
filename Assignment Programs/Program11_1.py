#1. Write a program which accepts one number and checks whether it is prime or not.
#Input: 11
#Output: Prime Number

def CheckPrime(No):
    if(No <= 1):
                print("Not a prime number : ")
                return 

    for i in range(2, No ,1):
        if(No % i == 0):
            print("Not a prime number")
            return
        
    print("Prime Number")
    
def main():
    No = int(input("Enter the number : "))
    CheckPrime(No)


if __name__ == "__main__":
    main()



