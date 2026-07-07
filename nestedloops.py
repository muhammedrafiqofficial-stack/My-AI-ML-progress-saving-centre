rows = int(input("How many rows :"))
columns = int(input("How many colomns :"))
symbol = input("Enter a symbol to use :")

for i in range(rows):
    for j in range(columns):
        print(symbol, end="")
    print()