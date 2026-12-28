#Write a program which accept name from user and display length of its name.
#Input : Marvellous Output : 10

def DisplayLength(Name):
    return len(Name)

def main():
    Name = input("Enter your name : ")
    StrLen = DisplayLength(Name)
    print(StrLen)

if __name__ == "__main__":
    main()