#Write a program which accepts one number and checks whether it is perfect number or not.
#Input: 6
#Output: Perfect Number

def CheckPerfect(No):
    Sum = 0
    for i in range(1, No, 1):
        if(No % i ==  0):
            Sum = Sum + i
    if(Sum == No):
        print("Perfect Number")
    else:
        print("Not Perfect")

def main():
    No = int(input("Enter the number : "))
    CheckPerfect(No)

if __name__ == "__main__":
    main()