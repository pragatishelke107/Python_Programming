#1.Write a program which accept N numbers from user and store it into List. Return addition of all elements from that List.
#Input : Number of elements : 6
#Input Elements : 13 5 45 7 4 56
#Output : 130

def Addition(Data):
    Sum = 0

    for i in Data:
        Sum = Sum + Data[i]
    return Sum 
    
def main():
    Data = []

    No = int(input("Enter the number of elements you want to print in list : "))

    for i in range(No):
        Elements = int(input("Enter the element : "))
        Data.append(Elements)

    print("Input Data : ", Data)

    Result = Addition(Data)
    print("Addition of Elements is : ",Result)

if __name__ == "__main__":
    main()