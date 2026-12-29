#Write a Python program that creates a list of 5 elements and accepts an index from the user. Display the element at that index. Handle the IndexError exception if the index is invalid.

def main():

    Data = [1, 2, 3, 4, 5]
    try:
        index = int(input("Enter the index:"))

        print("The element at index", index, "is :", Data[index])

    except IndexError:
        print("Invalid Index. Please enter the index between 0 and len(Data)-1.")
        


if __name__ == "__main__":
    main()