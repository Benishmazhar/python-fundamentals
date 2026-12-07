
"""
Program: Demonstrate Arithmetic Operators
Description: Demonstrates basic arithmetic operators.
"""

def main():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        print("\n--- Arithmetic Operations ---")

        print(f"Addition       (+)  = {a + b:.5f}")
        print(f"Subtraction    (-)  = {a - b:.5f}")
        print(f"Multiplication (*)  = {a * b:.5f}")

        if b != 0:
            print(f"Division       (/)  = {a / b:.5f}")
            print(f"Floor Division (//) = {a // b:.5f}")
            print(f"Modulus        (%)  = {a % b:.5f}")
        else:
            print("Division       (/)  = Cannot divide by zero.")
            print("Floor Division (//) = Cannot divide by zero.")
            print("Modulus        (%)  = Cannot divide by zero.")

        # Scientific notation keeps large results readable
        result = a ** b
        print(f"Exponentiation (**) = {result:.5e}")

    except (ValueError, OverflowError):
        print("Please enter valid numbers or a smaller exponent.")

if __name__ == "__main__":
    main()
