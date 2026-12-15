# Maximum and Minimum
def main():
    raw = input("Introdu numere intregi separate prin virgula: ").strip()
    numere = [int(x.strip()) for x in raw.split(",") if x.strip()]
    if not numere:
        print("Trebuie sa introduci cel putin un numar.")
    else:
        print(f"Maxim: {max(numere)}")
        print(f"Minim: {min(numere)}")


if __name__ == "__main__":
    main()
