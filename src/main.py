from datetime import date

from utils import add, subtract, multiply


def main():
    print("Sajib")
    print(date.today().isoformat())

    print("\nCalculator Demo")
    print(f"add(5, 3) = {add(5, 3)}")
    print(f"subtract(5, 3) = {subtract(5, 3)}")
    print(f"multiply(5, 3) = {multiply(5, 3)}")


if __name__ == "__main__":
    main()
