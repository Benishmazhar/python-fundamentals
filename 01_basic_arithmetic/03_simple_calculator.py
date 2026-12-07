"""
Program: Simple Calculator
Description: Performs addition, subtraction,
multiplication, and division.
"""

def main():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        print("\n--- Calculator Results ---")

        print(f"Addition       = {num1 + num2}")
        print(f"Subtraction    = {num1 - num2}")
        print(f"Multiplication = {num1 * num2}")

        if num2 != 0:
            print(f"Division       = {num1 / num2}")
        else:
            print("Division       = Cannot divide by zero.")

    except ValueError:
        print("Please enter valid numbers.")


if __name__ == "__main__":
    main()