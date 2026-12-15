def main():
    facultate = {
        "ALG": {
            "titlu": "Algoritmica",
            "credite": 5,
            "studenti": [("Ana", 9.5), ("Vlad", 7.0), ("Mara", 8.5)],
        },
        "BD": {
            "titlu": "Baze de Date",
            "credite": 6,
            "studenti": [("Ana", 8.0), ("Radu", 4.5), ("Elena", 9.0)],
        },
        "PO": {
            "titlu": "Programare Orientata",
            "credite": 5,
            "studenti": [("Vlad", 6.5), ("Elena", 10.0)],
        },
    }

    print("Nota al doilea student BD:", facultate["BD"]["studenti"][1][1])
    print("Curs IA:", facultate.get("IA", {"titlu": "Curs inexistent"}))

    facultate["PO"]["studenti"].append(("Mihai", 8.8))
    facultate["RE"] = {
        "titlu": "Retele de Calculatoare",
        "credite": 5,
        "studenti": [("Andrei", 9.2), ("Ioana", 7.8)],
    }

    for cod, info in facultate.items():
        studenti = info["studenti"]
        medie = sum(nota for _, nota in studenti) / len(studenti) if studenti else 0.0
        peste_850 = [nume for nume, nota in studenti if nota >= 8.50]
        print(f"{cod} ({info['titlu']}) | Media: {medie:.2f} | >= 8.50: {peste_850}")


if __name__ == "__main__":
    main()
