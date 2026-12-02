
import math

while True:
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Factorial")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. Logarithm")
    print("12. Exit")

    choice = input("Enter your choice: ")

    if choice == "12":
        print("Thank you for using the calculator!")
        break

    elif choice in ["1", "2", "3", "4", "5"]:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", num1 + num2)

        elif choice == "2":
            print("Result:", num1 - num2)

        elif choice == "3":
            print("Result:", num1 * num2)

        elif choice == "4":
            if num2 == 0:
                print("Cannot divide by zero!")
            else:
                print("Result:", num1 / num2)

        elif choice == "5":
            print("Result:", num1 ** num2)

    elif choice == "6":
        num = float(input("Enter a number: "))

        if num < 0:
            print("Square root of a negative number is not supported here.")
        else:
            print("Result:", math.sqrt(num))

    elif choice == "7":
        num = int(input("Enter a non-negative integer: "))

        if num < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            print("Result:", math.factorial(num))

    elif choice in ["8", "9", "10"]:
        angle = float(input("Enter angle in degrees: "))
        radians = math.radians(angle)

        if choice == "8":
            print("Result:", math.sin(radians))

        elif choice == "9":
            print("Result:", math.cos(radians))

        elif choice == "10":
            if math.cos(radians) == 0:
                print("Tangent is undefined for this angle.")
            else:
                print("Result:", math.tan(radians))

    elif choice == "11":
        num = float(input("Enter a positive number: "))

        if num <= 0:
            print("Logarithm is defined only for positive numbers.")
        else:
            print("Result:", math.log10(num))

    else:
        print("Invalid choice! Please try again.")
        
        