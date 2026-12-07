"""
Program: Area of Rectangle
Description: Calculates the area of a rectangle.
Formula: Area = Length * Width
"""

def main():
    try:
        length = float(input("Enter length: "))
        width = float(input("Enter width: "))

        if length < 0 or width < 0:
            print("Length and width cannot be negative.")
            return

        area = length * width

        print(f"Area of Rectangle = {area}")

    except ValueError:
        print("Please enter valid numbers.")


if __name__ == "__main__":
    main()