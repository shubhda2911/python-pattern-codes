n = int(input("Enter the number: "))

for i in range(n):          # row loop
    for j in range(n):      # column loop
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end="")
        else:
            print(" ", end="")
    print()  # move to next line
