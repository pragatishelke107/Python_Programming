'''
    iRow = 4
    iCol = 4

    $   *   *   *
    *   $   *   *
    *   *   $   *
    *   *   *   $  
'''
def PrintPattern(Row, Col):
    for i in range(Row):
        for j  in range(Col):
            if(i == j):
                print("$", end = " ")
            else:
                print("*", end = " ")
        print()
    

def main():
    Row = int(input("Enter number of rows : "))
    Col = int(input("Enter number of columns : "))

    PrintPattern(Row, Col)

if __name__ == "__main__":
    main()