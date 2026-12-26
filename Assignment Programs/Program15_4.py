#Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

Addition = lambda No1, No2 : No1 + No2

def main():
    Data = [1,2,3,4,5]

    print("Input Data : ",Data)

    rData = reduce(Addition, Data)

    print("Data after reduce : ",rData)

if __name__ == "__main__":
    main()