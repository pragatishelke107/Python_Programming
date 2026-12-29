#Write a Python program that accepts an integer from the user. Handle the ValueError exception if the user enters a string or invalid value instead of an integer.

def main():
    try:
        No = int(input("Enter the number:"))
        print(No)

    except ValueError:
        print("Invalid Input. Please enter a valid integer.")

if __name__ == "__main__":
    main()