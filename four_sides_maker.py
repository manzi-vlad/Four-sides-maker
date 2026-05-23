rows = int(input("enter the number of rows: "))
columns = int(input("Enter the number of columns: "))
mean = input("Enter the symbol: ")

for y in range(rows+1):
    for x in range(1, columns+1):
        print(mean, end=" ")
    print()

    