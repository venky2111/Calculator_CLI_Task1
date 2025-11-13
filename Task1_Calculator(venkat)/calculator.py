# -------------------------------------------------------------
# SIMPLE CALCULATOR PROGRAM
# Description: A CLI-based calculator using functions, loops, and conditionals.
# -------------------------------------------------------------

# Functions for arithmetic operations
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return a / b


# Function to show the calculator menu
def show_menu():
    print("\n----- SIMPLE CALCULATOR -----")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")
    print("-----------------------------")


# Main program loop
while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")

    if choice == '5':
        print("Exiting the calculator... Goodbye!")
        break

    elif choice in ('1', '2', '3', '4'):
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter valid numbers only.")
            continue

        if choice == '1':
            result = add(num1, num2)
            symbol = '+'
        elif choice == '2':
            result = sub(num1, num2)
            symbol = '-'
        elif choice == '3':
            result = mul(num1, num2)
            symbol = '*'
        elif choice == '4':
            result = div(num1, num2)
            symbol = '/'

        print(f"Result: {num1} {symbol} {num2} = {result}")

    else:
        print("Invalid choice! Please select a number between 1 and 5.")
