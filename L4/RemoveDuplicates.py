def main():
    while True:
        raw = input("\nIntrodu numere separate prin virgula: ").strip()
        numere = [int(x.strip()) for x in raw.split(",") if x.strip()]
        unice = list(dict.fromkeys(numere))

        print(", ".join(str(x) for x in unice))

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
