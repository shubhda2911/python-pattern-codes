n = int(input("Enter the number: "))

for i in range(n):          # rows
    for j in range(n):      # columns
        print("*", end=" ") # print star with space
    print()                 # move to next row
