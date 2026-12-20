def Addition(No1, No2):
    Result = None
    Result = No1 + No2
    return Result

def main():
    Ans = Addition(10,11)
    print(Ans)

    Ans = Addition(10.2, 11.5)
    print(Ans)

    Ans = Addition("Jay", "Ganesh")
    print(Ans)

if __name__ == "__main__":
    main()


#you can pass any type of para because python is loosely coupled and dynamically typed