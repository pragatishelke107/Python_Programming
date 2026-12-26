#Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

from functools import reduce

FindMax = lambda No1, No2 : No1 if No1 < No2 else No2

def main():
    Data = [1,2,3,4,5]

    print("Input Data : ",Data)

    rData = reduce(FindMax, Data)

    print("Data after reduce : ",rData)

if __name__ == "__main__":
    main()