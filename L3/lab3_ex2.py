def main():
    puncte = [
        ("Depozit", 45.79, 24.15),
        ("Client A", 45.81, 24.18),
        ("Client B", 45.75, 24.12),
    ]

    for nume, lat, lon in puncte:
        print(f"Locatie: {nume} | Lat: {lat} | Lon: {lon}")

    try:
        puncte[0][1] = 46.00
    except TypeError as err:
        print(f"Eroare asteptata: {err}")

    atelier_python = ["Andrei", "Elena", "Mihai", "Elena", "Cristina"]
    atelier_sql = ["Mihai", "Cristina", "Radu", "Ioana", "Radu"]

    set_python = set(atelier_python)
    set_sql = set(atelier_sql)

    print("Reuniune:", set_python | set_sql)
    print("Ambele ateliere:", set_python & set_sql)
    print("Doar Python:", set_python - set_sql)
    print("Un singur atelier:", set_python ^ set_sql)


if __name__ == "__main__":
    main()
