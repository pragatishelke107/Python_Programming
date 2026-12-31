'''
    iRow = 4
    iCol = 4

    #   @   #   @
    #   @   #   @
    #   @   #   @
    #   @   #   @
'''
def PrintPattern(Row, Col):
    Cnt = 1
    for i in range(1,Row+1):
        for j  in range(1,Col+1):
            if(j % 2 == 0):
                print("$", end = " ")
            else:
                print("*", end = " ")

            Cnt = Cnt + 1
        print()

def main():
    Row = int(input("Enter number of rows : "))
    Col = int(input("Enter number of columns : "))

    PrintPattern(Row, Col)

if __name__ == "__main__":
    main()
