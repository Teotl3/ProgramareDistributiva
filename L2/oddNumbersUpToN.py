def main():
    while True:
        n = int(input("\nIntrodu un numar n: "))
        impare = [nr for nr in range(1, n + 1, 2)]
        print(", ".join(str(nr) for nr in impare))

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
