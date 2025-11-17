again = "yes"

while again == "yes":
    print("Calculator")

    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    operator = input("Enter operation (+, -, *, /, **): ")

    if operator == "+":
        print(num1 + num2)
    elif operator == "-":
        print(num1 - num2)
    elif operator == "*":
        print(num1 * num2)
    elif operator == "/":
        if num2 == 0:
            print("Error: can't divide by zero")
        else:
            print(num1 / num2)
    elif operator == "**":
        print(num1 ** num2)
    else:
        print("Invalid operator")

    if num1 > num2:
        print("num1 is greater than num2")
    elif num1 < num2:
        print("num1 is less than num2")
    else:
        print("num1 is equal to num2")

    if num1 > 0:
        print("num1 is positive")
    elif num1 < 0:
        print("num1 is negative")
    else:
        print("num1 is zero")

    if num2 > 0:
        print("num2 is positive")
    elif num2 < 0:
        print("num2 is negative")
    else:
        print("num2 is zero")

    again = input("\nDo you want to calculate again? (yes/no): ").lower()

print("Thank you for using the calculator!")