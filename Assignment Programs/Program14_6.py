#Write a lambda function which accepts one number and returns True if number is odd otherwise False.

PrintOdd = lambda No : True if No%2 != 0 else False

def main():
    No = int(input("Enter the number : "))
    
    Result = PrintOdd(No)
    print(Result)

if __name__ == "__main__":
    main()



