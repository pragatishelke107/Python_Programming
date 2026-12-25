#Write a program which accepts one number and prints binary equivalent.

def DisplayBinary(No):
    Binary = ""

    while No > 0:
        Rem = No % 2
        Binary = str(Rem) + Binary
        No = No // 2

    print("Binary equivalent :", Binary)


def main():
    No = int(input("Enter the number : "))
    DisplayBinary(No)


if __name__ == "__main__":
    main()