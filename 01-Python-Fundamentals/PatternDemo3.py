'''
    iRow = 4
    iCol = 4

    *   *   *   *
    $   $   $   $
    *   *   *   *
    $   $   $   $
'''
def PrintPattern(Row, Col):
    for i in range(1,Row+1):
        for j  in range(1,Col+1):
            if(i % 2 == 0):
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
