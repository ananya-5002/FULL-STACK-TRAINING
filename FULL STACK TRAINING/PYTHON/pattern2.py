n = int (input ("enter value of n: "))
for row in range(1,n+1):
    for col in range(1,n+1):
        if col>=row and col<=n:
            print("*",end =" ")
        else:
            print(" ",end=" ")
    print()