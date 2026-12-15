def main():
    while True:
        numere = [int(x.strip()) for x in input("\nIntrodu numere separate prin virgula: ").split(",") if x.strip()]
        unice = list(dict.fromkeys(numere))
        print(", ".join(str(x) for x in unice))

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
