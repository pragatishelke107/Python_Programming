import os
import multiprocessing

def SumEven():
    print("SumEven process started with PID : ",os.getpid)
    print("PID of parent process of SumEven is : ",os.getppid())


def SumOdd():
    print("SumOdd process started with PID : ",os.getpid())
    print("PID of parent process of SumOdd is : ",os.getppid())


def main():
    print("Main process started with PID : ",os.getpid())
    print("PID of parent process of main process : ",os.getppid())

    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main process terminated...")

if __name__ == "__main__":
    main()





#Multi threaded appln