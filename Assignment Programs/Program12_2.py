#2. Write a program which accepts one number and prints its factors.
#Input: 12
#Output: 1 2 3 4 6 12

def PrintFactor(No):
    for i in range(1,No+1,1):
        if(No%i == 0):
            print(i, end=" ")  

def main():
    No = int(input("Enter the number : "))
    PrintFactor(No) 

if __name__ == "__main__":
    main()