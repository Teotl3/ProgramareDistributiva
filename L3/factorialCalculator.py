def factorial(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res


def main():
    while True:
        n = int(input("\nIntrodu un numar intreg (>= 0): "))
        if n < 0:
            print("Eroare! Numarul trebuie sa fie >= 0.")
        else:
            print(f"{n}! = {factorial(n)}")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
