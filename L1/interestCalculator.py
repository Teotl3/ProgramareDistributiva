# Interest Calculator
principal = float(input("Suma initiala: "))
rate = float(input("Rata anuala a dobanzii (%): "))
time = float(input("Timpul (ani): "))

interest = (principal * rate * time) / 100
total = principal + interest
print(f"Dobanda: {interest:.2f} | Total: {total:.2f}")
