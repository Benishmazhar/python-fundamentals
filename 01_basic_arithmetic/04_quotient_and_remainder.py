"""
Program: Quotient and Remainder
Description: Calculates floor quotient and
remainder using // and % operators.
"""

def main():
    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))

        if num2 == 0:
            print("Cannot divide by zero.")
            return

        quotient = num1 // num2
        remainder = num1 % num2

        print(f"Quotient = {quotient}")
        print(f"Remainder = {remainder}")

    except ValueError:
        print("Please enter valid integers.")


if __name__ == "__main__":
    main()