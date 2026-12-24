#5. Write a program which accepts one number and checks whether it is palindrome or not.
#Input: 121
#Output: Palindrome

def CheckPallindrome(No):
    Original = No
    Reverse = 0
    while(No > 0):
        Remainder = No % 10
        Reverse = (Reverse * 10) + Remainder
        No = No // 10
    if(Reverse == Original):
        return True
    else:
        return False
    
def main():
    No = int(input("Enter the number : "))
    Result = CheckPallindrome(No)

    if(Result == True):
        print("Number is pallindrome")
    else:
        print("Number is not pallindrome")

if __name__ == "__main__":
    main()
   