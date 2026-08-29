from datetime import date

from utils import add, subtract, multiply, divide


def main():
    print("Sajib")
    print(date.today().isoformat())

    print("\nCalculator Demo")
    print(f"add(5, 3) = {add(5, 3)}")
    print(f"subtract(5, 3) = {subtract(5, 3)}")
    print(f"multiply(5, 3) = {multiply(5, 3)}")
    print(f"divide(6, 3) = {divide(6, 3)}")

    print("\nError Handling Demo")
    try:
        divide(5, 0)
    except ValueError as error:
        print(f"Handled error: {error}")

    try:
        add(5, "three")
    except TypeError as error:
        print(f"Handled error: {error}")


if __name__ == "__main__":
    main()
