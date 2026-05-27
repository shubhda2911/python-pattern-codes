n = int(input("Enter the number of rows: "))

num = 1  # start with 1

for i in range(1, n+1):       # rows
    for j in range(1, i+1):   # numbers in each row
        print(num, end=" ")   # print current number
        num += 1              # increment for next position
    print()                    # move to next row
