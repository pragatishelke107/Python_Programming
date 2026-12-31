'''
    iRow = 4
    iCol = 4

    A   B   C   D
    A   B   C   D
    A   B   C   D
    A   B   C   D   
'''
def PrintPattern(Row, Col):
    for i in range(Row):
        for j  in range(Col):
            
            print(chr(65 + j), end = " ")
   
        print()

def main():
    Row = int(input("Enter number of rows : "))
    Col = int(input("Enter number of columns : "))

    PrintPattern(Row, Col)

if __name__ == "__main__":
    main()