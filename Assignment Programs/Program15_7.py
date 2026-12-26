#Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

GreaterStr = lambda Str : len(Str) > 5

def main():
    Data = ["Red", "Green", "Pink", "Black", "Yellow"]

    print("Original Data : ", Data)

    fData = list(filter(GreaterStr, Data))

    print("Data after filter : ", fData)

if __name__ == "__main__":
    main()