n = int(input("Enter the number: "))

for i in range(1, n+1):          # rows
    for j in range(1, i+1):      # numbers in each row
        print(j, end=" ")        # print numbers
    print()                       # move to next row
