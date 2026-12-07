"""
Program: Square and Cube of a Number
Description: Calculates the square and cube
of a number entered by the user.
"""

def main():
    try:
        number = float(input("Enter a number: "))

        square = number ** 2
        cube = number ** 3

        print(f"Square = {square}")
        print(f"Cube = {cube}")

    except ValueError:
        print("Please enter a valid number.")


if __name__ == "__main__":
    main()