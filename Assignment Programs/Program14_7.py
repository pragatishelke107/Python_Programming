#Write a lambda function which accepts one number and returns True if divisible by 5.

FindDivisibleBy = lambda No : True if No%5 == 0 else False

def main():
    No = int(input("Enter the number : "))
    
    Result = FindDivisibleBy(No)
    print(Result)

if __name__ == "__main__":
    main()



