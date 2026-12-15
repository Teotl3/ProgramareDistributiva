def main():
    date_brute = " PRD-101: Laptop: 4200; PRD-102: Mouse: 120; PRD-103: Monitor: 950; PRD-104: Tastatura: 280; PRD-105:Casti: 350 "
    inregistrari = date_brute.strip().split("; ")
    print("Inregistrari:", inregistrari)

    denumiri = []
    coduri_numerice = []

    for item in inregistrari:
        parti = [p.strip() for p in item.split(":")]
        coduri_numerice.append(parti[0][4:])
        denumiri.append(parti[1])

    print("Denumiri:", denumiri)
    print("Coduri numerice:", coduri_numerice)
    print("Primele 3 produse:", denumiri[:3])
    print("Ultimele 2 produse:", denumiri[-2:])
    print("Pozitii impare:", denumiri[1::2])
    print("Ordine inversa:", denumiri[::-1])

    denumiri[1:3] = ["Mouse Wireless", "Monitor 4K"]
    print("Denumiri actualizate:", denumiri)


if __name__ == "__main__":
    main()
