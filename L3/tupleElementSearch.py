def main():
    while True:
        tupla = tuple(x.strip() for x in input("\nIntrodu valori separate prin virgula: ").split(",") if x.strip())
        valoare = input("Cauta valoarea: ").strip()

        if valoare in tupla:
            print(f"{valoare} se regaseste in tupla la indexul {tupla.index(valoare)}.")
        else:
            print(f"{valoare} nu se regaseste in tupla.")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
