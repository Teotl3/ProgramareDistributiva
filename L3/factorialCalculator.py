# Factorial Calculator
def factorial(n: int) -> int:
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res


def main():
    n = int(input("Introdu un numar intreg (>= 0): "))
    if n < 0:
        print("Eroare! Numarul trebuie sa fie >= 0.")
    else:
        print(f"{n}! = {factorial(n)}")


if __name__ == "__main__":
    main()
