#Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

FindSqaure = lambda No : No ** 2

def main():
    Data = [1,2,3,4,5]

    print("Input Data : ",Data)

    mData = list(map(FindSqaure, Data))

    print("Data after map : ",mData)

if __name__ == "__main__":
    main()