def main():
    while True:
        raw = input("\nIntrodu valori separate prin virgula: ").strip()
        tupla = tuple(x.strip() for x in raw.split(",") if x.strip())
        cautat = input("Cauta valoarea: ").strip()

        print(f"tupla: {tupla}")
        if cautat in tupla:
            idx = tupla.index(cautat)
            print(f"{cautat} se regaseste in tupla la indexul {idx}.")
        else:
            print(f"{cautat} nu se regaseste in tupla.")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
