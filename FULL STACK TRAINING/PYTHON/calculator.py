while True:
    print("*" * 30)
    print("WELCOME TO MY CALCULATOR".center(30))
    print("*" * 30)
    
    print("Select an option:")
    print("1. add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Square Root")
    print("6. Exit")
    
    try:
        choice = int(input("enter your choice (1-6): "))
    except ValueError:
        print("Invalid input.\n")
        continue

    if choice == 6:
        print("👋 Exiting calculator. Goodbye!")
        break

    # For sqrt, only one number is needed
    if choice == 5:
        num = float(input("Enter number: "))
        if num < 0:
            print("Cannot find square root of a negative number!\n")
        else:
            print("√{} = {:.2f}\n".format(num, math.sqrt(num)))
        continue

    # For other operations, take two numbers
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print(" please enter valid numbers!\n")
        continue

    if choice == 1:
        print("Result = ", num1 + num2)
    elif choice == 2:
        print("Result = ", num1 - num2)
    elif choice == 3:
        print("Result = ", num1 * num2)
    elif choice == 4:
        if num2 == 0:
            print(" Division by zero not allowed!")
        else:
            print("Result = ", num1 / num2)
    else:
        print(" Invalid choice! Please select between 1 and 6.")

    print()  # add a blank line for readability
