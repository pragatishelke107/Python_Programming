#Write a program which accept one number and display below pattern.
#Input : 5
#Output : * * * * *
#* * * *
#* * *
#* *
#*

def DisplayPatterns(No):
    for i in range(No):
        for j in range(No-i,0,-1):
            print("*", end=" ")
        print()

def main():

    No = int(input("Enter the number : "))

    DisplayPatterns(No)

if __name__ == "__main__":
    main()