number = 1
A = int(input("Give the number of rows :"))
for i in range(1, A + 1):
    for D in range(1, i+1):
        print(number, end=" ")
        number = number + 1
    print()