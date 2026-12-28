#Write a program which accept N numbers from user and store it into List. Return Minimum number from that List.
#Input : Number of elements : 4
#Input Elements : 13 5 45 7
#Output : 5

def FindMin(Data):
    Min = Data[0]

    for No in Data:
        if(No < Min):
            Min = No

    return Min

def main():
    Data = []

    No = int(input("Enter the number of elements you want to print : "))

    for i in range(No):
        Elements = int(input("Enter the element : "))
        Data.append(Elements)

    print("Input Data : ",Data)

    Result = FindMin(Data)

    print("Minimum Number : ",Result)

if __name__ == "__main__":
    main()