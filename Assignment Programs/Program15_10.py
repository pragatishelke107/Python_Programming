#Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

CountEven = lambda No : No % 2 == 0

def main():
    Data = [1,2,3,4,5]

    print("Input Data : ",Data)

    fData = list(filter(CountEven, Data))

    print("Data after filter : ",fData)

    print("Count of even numbers : ",len(fData))

if __name__ == "__main__":
    main()