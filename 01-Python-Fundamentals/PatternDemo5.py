'''
    iRow = 4
    iCol = 4

    A   A   A   A   
    A   A   A   A   
    A   A   A   A   
    A   A   A   A   
'''
def PrintPattern(Row, Col):
    for i in range(1,Row+1):
        for j  in range(1,Col+1):
            
            print("A", end = " ")
   
        print()

def main():
    Row = int(input("Enter number of rows : "))
    Col = int(input("Enter number of columns : "))

    PrintPattern(Row, Col)

if __name__ == "__main__":
    main()