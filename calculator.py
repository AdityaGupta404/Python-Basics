import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    return a / b

def modulus(a, b):
    return a % b

def power(a, b):
    return a ** b

def floor_division(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    return a // b

while True:
    clear()
    print("=" * 40)
    print("        PYTHON CALCULATOR")
    print("=" * 40)
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Floor Division")
    print("8. Exit")
    print("=" * 40)

    choice = input("Enter your choice (1-8): ")

    if choice == "8":
        print("\nThanks for using the calculator!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6", "7"]:
        input("\nInvalid choice! Press Enter...")
        continue

    try:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        input("\nPlease enter valid numbers. Press Enter...")
        continue

    if choice == "1":
        result = add(num1, num2)

    elif choice == "2":
        result = subtract(num1, num2)

    elif choice == "3":
        result = multiply(num1, num2)

    elif choice == "4":
        result = divide(num1, num2)

    elif choice == "5":
        result = modulus(num1, num2)

    elif choice == "6":
        result = power(num1, num2)

    elif choice == "7":
        result = floor_division(num1, num2)

    print("\nResult:", result)

    again = input("\nDo another calculation? (y/n): ").lower()
    if again != "y":
        print("\nGoodbye!")
        break