# Tuple Element Search
def main():
    raw = input("Introdu valori separate prin virgula: ").strip()
    tupla = tuple(x.strip() for x in raw.split(",") if x.strip())
    cautat = input("Cauta valoarea: ").strip()

    print(f"tupla: {tupla}")
    if cautat in tupla:
        print(f"{cautat} se regaseste in tupla la indexul {tupla.index(cautat)}.")
    else:
        print(f"{cautat} nu se regaseste in tupla.")


if __name__ == "__main__":
    main()
