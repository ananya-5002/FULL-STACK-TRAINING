n = int (input ("enter value of n: "))
for row in range(1,n+1):
    for col in range(1,2*n):
        if row!=1 and col>=n-row+2 and col<=n+row-2:
            print(" ",end =" ")
        else:
            print("*",end=" ")
        
        
    print()
    