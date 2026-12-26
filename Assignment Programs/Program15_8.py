#Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

CheckDivisibility = lambda No : (No % 3 == 0) and (No % 5 == 0) 

def main():
    Data = [1,2,3,4,5,15]

    print("Original Data : ", Data)

    fData = list(filter(CheckDivisibility, Data))

    print("Data after filter : ",fData)

if __name__ == "__main__":
    main()