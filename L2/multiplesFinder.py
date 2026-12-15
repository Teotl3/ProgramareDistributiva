def main():
    while True:
        x = int(input("\nIntrodu numarul x: "))
        y = int(input("Introdu numarul y: "))

        if x == 0:
            print("x nu poate fi 0.")
        elif x > 0:
            print(list(range(x, y, x)))
        else:
            print([nr for nr in range(y - 1, x * 10 - 1, -1) if nr % x == 0 and nr < y])

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
