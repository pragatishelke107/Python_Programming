#Write a program which accept one number form user and return addition of its factors.
#Input : 12 Output : 16 (1+2+3+4+6)

def SumFactors(No):
    Sum  = 0

    for i in range(1, No+1, 1):
        if(No % i == 0):
            Sum = Sum + i

    return Sum 

def main():
    No = int(input("Enter the number : "))

    print(SumFactors(No))

if __name__ == "__main__":
    main()
