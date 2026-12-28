#Write a program which accept one number for user and check whether number is prime or not.
#Input : 5 Output : It is Prime Number

def ChkPrime(No):

    for i in range(2, No, 1):
        if(No % i == 0):
            return False
    return True

def main():
    No = int(input("Enter the number : "))

    Ans = (ChkPrime(No))

    if(Ans == True):
        print("It is Prime Number")
    else:
        print("It is not Prime Number")

if __name__ == "__main__":
    main()
