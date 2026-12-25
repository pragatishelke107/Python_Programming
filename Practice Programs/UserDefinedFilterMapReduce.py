def CheckEven(No):
    return ((No % 2) == 0)

def filterX(Task, Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        if(Ret == True):
            Result.append(no)
    return Result

def Increment(No):
    return No + 1

def mapX(Task, Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)
        
    return Result

def Addition(A, B):
    return A+B

 #3,5,7,9
def reduceX(Task, Elements):
    Ret = 0
    for no in Elements:
        Ret = Task(Ret,no)
    return Ret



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