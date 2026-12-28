#Write a program which accept one number and display below pattern.
#Input : 5
#Output : 
# * * * * *
# * * * * *
# * * * * *
# * * * * *
# * * * * *

def DisplayPattern():
    for i in range(5):
        for i in range(5):
            print("*", end = " ")
        print()
    
        
def main():
    DisplayPattern()

if __name__ == "__main__":
    main()