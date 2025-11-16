#to create a command line calculator
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def sprt(a):
    return a*a
while True:
    print("*"30)
    print("welcome to my calculator".center(30))
    print("select an option\n1. Add\n2. Sub\n3. Mul\n4. Div\n5. Sqrt\n6. Exit\7")
    choice = int(input())
    num1 = int(input("enter first number"))
    num2 = int(input("enter second number"))
    if choice==1:
        print(add(num1,num2))
    elif choice==2:
        print(aub(num1,num2))
    elif choice==3:
        print(mul(num1,num2))
    elif choice==4:
        print(div(num1,num2))
    elif choice==5:
        print(sprt(num1))
    else:
        print("wrong choice.")
    x = int(input("to exit press 0."))
    if(x==0):
        break 
        