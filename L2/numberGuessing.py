# Number Guessing
import random

secret = random.randint(1, 20)
for incercare in range(1, 6):
    ghicire = int(input(f"Incercarea {incercare}/5 - Introdu un numar: "))
    if ghicire == secret:
        print("Corect!")
        break
    print("Prea mare" if ghicire > secret else "Prea mic")
else:
    print(f"Ai ramas fara incercari. Numarul era {secret}.")
