import random


def main():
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


if __name__ == "__main__":
    main()
