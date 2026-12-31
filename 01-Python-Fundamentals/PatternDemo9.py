'''
    iRow = 4
    iCol = 4

    #   2   3   4
    1   #   3   4
    1   2   #   4
    1   2   3   #   
'''
def PrintPattern(Row, Col):
    for i in range(1,Row+1):
        for j  in range(1,Col+1):

            if(i == j):
                print("#", end = " ")   

            else:
                print(j, end = " ")
   
        print()

def main():
    Row = int(input("Enter number of rows : "))
    Col = int(input("Enter number of columns : "))

    PrintPattern(Row, Col)

if __name__ == "__main__":
    main()