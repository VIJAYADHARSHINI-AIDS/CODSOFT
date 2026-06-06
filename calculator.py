import math
history = []
while True:
    print("================================")
    print("  viji's Calculator")
    print("================================")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Square Root")
    print("7. View History")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "8":
        print("Thank you for using my calculator!")
        break

    elif choice == "7":
        print("\n History:")
        if len(history)==0:
            print("No calculations yet")
        else:
          for item in history:
            print(item)

    elif choice == "6":
        num = float(input("Enter number: "))
        result = math.sqrt(num)
        print("Result =", result)
        history.append(f"√{num} = {result}")

    elif choice in ["1", "2", "3", "4", "5"]:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            result = num1 + num2
            operation = "+"

        elif choice == "2":
            result = num1 - num2
            operation = "-"

        elif choice == "3":
            result = num1 * num2
            operation = "*"

        elif choice == "4":
            if num2 == 0:
                print("Cannot divide by zero!")
                continue
            result = num1 / num2
            operation = "/"

        elif choice == "5":
            result = num1 ** num2
            operation = "^"

        print("Result =", result)
        history.append(f"{num1} {operation} {num2} = {result}")

    else:
        print("Invalid choice!")