def main():
    while True:
        numere = [int(x.strip()) for x in input("\nIntrodu numere separate prin virgula: ").split(",") if x.strip()]
        if not numere:
            print("Introdu cel putin un numar.")
        else:
            print("Max:", max(numere))
            print("Min:", min(numere))

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
