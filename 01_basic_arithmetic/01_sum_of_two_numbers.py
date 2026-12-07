"""
Program: Sum of Two Numbers
Description: Takes two numbers from the user
and displays their sum.
"""

def main():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        total = num1 + num2

        print(f"Sum = {total}")

    except ValueError:
        print("Please enter valid numbers.")


if __name__ == "__main__":
    main()