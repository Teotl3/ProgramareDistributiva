def main():
    while True:
        numar = int(input("\nIntrodu un numar intreg: "))
        print("Par" if numar % 2 == 0 else "Impar")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
