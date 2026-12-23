#5.Write a program which accepts one number and prints all odd numbers till that number.


def PrintOdd(No):
   
    for i in range(1, No+1, 1):
        if(i % 2 != 0):
            print(i)
            
def main():
    No = int(input("Enter the number : "))

    PrintOdd(No)

if __name__ == "__main__":
    main()