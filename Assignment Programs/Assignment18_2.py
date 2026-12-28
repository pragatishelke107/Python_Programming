#Write a program which accept N numbers from user and store it into List. Return Maximum number from that List.
#Input : Number of elements : 7
#Input Elements : 13 5 45 7 4 56 34
#Output : 56


def FindMax(Data):
    Max = Data[0]

    for i in range(len(Data)):
        if(Data[i] > Max):
            Max = Data[i]

    return Max


def main():
    Data = []

    No = int(input("Enter the number of elements you want to print : "))

    for i in range(No):
        Elements = int(input("Enter the element : "))
        Data.append(Elements)

    print("Input Data : ",Data)

    Result = FindMax(Data)

    print("Maximun Element : ",Result)

if __name__ == "__main__":
    main()