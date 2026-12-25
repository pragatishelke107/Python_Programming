#Write a lambda function which accepts two numbers and returns maximum number.

FindMax = lambda No1, No2 : No1 if No1 > No2 else No2

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    
    Max = FindMax(No1, No2)
    print("Maximun number is : ",Max)

if __name__ == "__main__":
    main()

