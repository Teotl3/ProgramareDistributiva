def main():
    while True:
        temp_c = float(input("\nTemperatura in grade Celsius: "))
        temp_f = (temp_c * 9 / 5) + 32
        print(f"Fahrenheit: {temp_f:.2f}")

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
