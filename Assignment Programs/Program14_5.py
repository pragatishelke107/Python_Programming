#Write a lambda function which accepts one number and returns True if number is even otherwise False.

PrintEven = lambda No : True if No%2 == 0 else False

def main():
    No = int(input("Enter the number : "))
    
    Result = PrintEven(No)
    print(Result)

if __name__ == "__main__":
    main()



