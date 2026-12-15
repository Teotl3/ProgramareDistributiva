import copy
import math
import random


# ================= L1 =================

def interest_calculator():
    while True:
        principal = float(input("\nSuma initiala: "))
        rate = float(input("Rata anuala a dobanzii (%): "))
        time = float(input("Timpul (ani): "))

        interest = (principal * rate * time) / 100
        total = principal + interest
        print(f"Dobanda: {interest:.2f} | Total: {total:.2f}")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


def odd_or_even():
    while True:
        numar = int(input("\nIntrodu un numar intreg: "))
        print("Par" if numar % 2 == 0 else "Impar")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


def temperature_converter():
    while True:
        temp_c = float(input("\nTemperatura in grade Celsius: "))
        temp_f = (temp_c * 9 / 5) + 32
        print(f"Fahrenheit: {temp_f:.2f}")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


# ================= L2 =================

def grading_system():
    while True:
        scor = float(input("\nIntrodu scorul procentual (0-100): "))
        if scor < 0 or scor > 100:
            print("Scorul trebuie sa fie intre 0 si 100.")
        elif scor >= 90:
            print("Nota A")
        elif scor >= 80:
            print("Nota B")
        elif scor >= 70:
            print("Nota C")
        elif scor >= 60:
            print("Nota D")
        else:
            print("Nota F")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


def multiples_finder():
    while True:
        x = int(input("\nIntrodu numarul x: "))
        y = int(input("Introdu numarul y: "))

        if x == 0:
            print("x nu poate fi 0.")
        elif x > 0:
            print(list(range(x, y, x)))
        else:
            print([nr for nr in range(y - 1, x * 10 - 1, -1) if nr % x == 0 and nr < y])

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


def number_guessing():
    while True:
        secret = random.randint(1, 20)
        for incercare in range(1, 6):
            ghicire = int(input(f"\nIncercarea {incercare}/5 - Introdu un numar: "))
            if ghicire == secret:
                print("Corect!")
                break
            print("Prea mare" if ghicire > secret else "Prea mic")
        else:
            print(f"Ai ramas fara incercari. Numarul era {secret}.")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


# ================= L3 =================

def is_palindrome(word):
    if not word.isalpha():
        return None
    clean = word.lower()
    return clean == clean[::-1]


def palindrome_checker():
    while True:
        word = input("\nIntrodu un cuvant: ").strip()
        rez = is_palindrome(word)
        if rez is None:
            print("Eroare! Introdu doar litere.")
        elif rez:
            print(f"Cuvantul '{word}' este palindrom.")
        else:
            print(f"Cuvantul '{word}' NU este palindrom.")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


def factorial(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res


def factorial_calculator():
    while True:
        n = int(input("\nIntrodu un numar intreg (>= 0): "))
        if n < 0:
            print("Eroare! Numarul trebuie sa fie >= 0.")
        else:
            print(f"{n}! = {factorial(n)}")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def distance_between_points():
    while True:
        x1 = float(input("\nx1: "))
        y1 = float(input("y1: "))
        x2 = float(input("x2: "))
        y2 = float(input("y2: "))
        print(f"Distanta: {distance(x1, y1, x2, y2):.4f}")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


def lab3_ex1():
    date_brute = " PRD-101: Laptop: 4200; PRD-102: Mouse: 120; PRD-103: Monitor: 950; PRD-104: Tastatura: 280; PRD-105:Casti: 350 "
    inregistrari = date_brute.strip().split("; ")
    denumiri = []
    coduri = []
    for item in inregistrari:
        parti = [p.strip() for p in item.split(":")]
        coduri.append(parti[0][4:])
        denumiri.append(parti[1])
    print("Denumiri:", denumiri)
    print("Coduri:", coduri)
    print("Primele 3:", denumiri[:3])
    print("Ultimele 2:", denumiri[-2:])
    print("Pozitii impare:", denumiri[1::2])
    print("Invers:", denumiri[::-1])
    denumiri[1:3] = ["Mouse Wireless", "Monitor 4K"]
    print("Actualizate:", denumiri)


def lab3_ex2():
    set_python = {"Andrei", "Elena", "Mihai", "Cristina"}
    set_sql = {"Mihai", "Cristina", "Radu", "Ioana"}
    print("Reuniune:", set_python | set_sql)
    print("Ambele:", set_python & set_sql)
    print("Doar Python:", set_python - set_sql)
    print("Un singur atelier:", set_python ^ set_sql)


def lab3_ex3():
    initiale = [["Ana", "Vlad"], ["Mara", "Radu"]]
    alias = initiale
    shallow = copy.copy(initiale)
    deep = copy.deepcopy(initiale)
    shallow[0].append("Sorin")
    alias.append(["Ion", "Ioana"])
    print("initiale:", initiale)
    print("shallow: ", shallow)
    print("deep:    ", deep)


def lab3_ex4():
    facultate = {
        "ALG": {"titlu": "Algoritmica", "studenti": [("Ana", 9.5), ("Vlad", 7.0), ("Mara", 8.5)]},
        "BD": {"titlu": "Baze de Date", "studenti": [("Ana", 8.0), ("Radu", 4.5), ("Elena", 9.0)]},
        "PO": {"titlu": "Programare Orientata", "studenti": [("Vlad", 6.5), ("Elena", 10.0), ("Mihai", 8.8)]},
        "RE": {"titlu": "Retele de Calculatoare", "studenti": [("Andrei", 9.2), ("Ioana", 7.8)]},
    }
    for cod, info in facultate.items():
        st = info["studenti"]
        medie = sum(n for _, n in st) / len(st)
        peste = [nume for nume, n in st if n >= 8.50]
        print(f"{cod} ({info['titlu']}) | Medie: {medie:.2f} | >=8.50: {peste}")


MENIU = {
    "1": ("L1 - interestCalculator", interest_calculator),
    "2": ("L1 - oddOrEven", odd_or_even),
    "3": ("L1 - temperatureConverter", temperature_converter),
    "4": ("L2 - gradingSystem", grading_system),
    "5": ("L2 - multiplesFinder", multiples_finder),
    "6": ("L2 - numberGuessing", number_guessing),
    "7": ("L3 - palindromeChecker", palindrome_checker),
    "8": ("L3 - factorialCalculator", factorial_calculator),
    "9": ("L3 - distanceBetweenPoints", distance_between_points),
    "10": ("L3 - lab3_ex1", lab3_ex1),
    "11": ("L3 - lab3_ex2", lab3_ex2),
    "12": ("L3 - lab3_ex3", lab3_ex3),
    "13": ("L3 - lab3_ex4", lab3_ex4),
}


def main():
    while True:
        print("\n=== ProgramareDistribuita (L1 - L3) ===")
        for key, (label, _) in MENIU.items():
            print(f"{key}. {label}")
        print("0. Iesire")

        opt = input("\nAlege optiunea: ").strip()
        if opt == "0":
            break
        if opt in MENIU:
            MENIU[opt][1]()
        else:
            print("Optiune invalida.")


if __name__ == "__main__":
    main()
