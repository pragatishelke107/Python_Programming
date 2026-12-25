from MarvellousTools import *

CheckEven = lambda No : ((No % 2) == 0)

Increment = lambda No : No + 1

Addition = lambda A, B : A+B


def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    print("Input Data : ", Data)

    FData = list(filterX(CheckEven, Data))         #2,4,6,8

    print("Data after filter : ",FData)

    mData = list(mapX(Increment, FData))           #3,5,7,9

    print("Data after map : ",mData)

    RData = reduceX(Addition, mData)               #24

    print("Data after reduce : ", RData)



if __name__== "__main__":
    main()