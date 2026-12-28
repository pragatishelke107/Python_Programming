#4.Write a program which accept N numbers from user and store it into List. Accept one another number from user and return frequency of that number from List.
#Input : Number of elements : 11
#Input Elements : 13 5 45 7 4 56 5 34 2 5 65
#Element to search : 5
#Output : 3

def ChkDigitFrequency(Data, Search):
    Count = 0

    for No in Data:
        if(No == Search):
            Count = Count + 1

    return Count

def main():
    Data = []

    No = int(input("Enter the number of elements you want to print : "))

    for i in range(No):
        Elements = int(input( "Enter the element : "))
        Data.append(Elements)

    print("Input Data :",Data)

    Search = int(input("Enter the element you want to search : "))
    Result = ChkDigitFrequency(Data, Search)
    print("Frequency of",Search,"is :",Result)

if __name__ == "__main__":
    main()

