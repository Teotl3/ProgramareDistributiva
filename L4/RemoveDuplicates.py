# Remove Duplicates
def main():
    raw = input("Introdu numere separate prin virgula: ").strip()
    numere = [int(x.strip()) for x in raw.split(",") if x.strip()]
    unice = list(dict.fromkeys(numere))
    print(", ".join(str(x) for x in unice))


if __name__ == "__main__":
    main()
