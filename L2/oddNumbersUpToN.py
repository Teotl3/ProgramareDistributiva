# Odd Numbers Up To N
n = int(input("Introdu un numar n: "))
impare = [nr for nr in range(1, n + 1, 2)]
print(", ".join(str(nr) for nr in impare))
