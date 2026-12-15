def main():
    while True:
        principal = float(input("\nSuma initiala: "))
        rate = float(input("Rata anuala a dobanzii (%): "))
        time = float(input("Timpul (ani): "))

        interest = (principal * rate * time) / 100
        total = principal + interest
        print(f"Dobanda: {interest:.2f} | Total: {total:.2f}")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
