def is_palindrome(word):
    if not word.isalpha():
        return None
    clean = word.lower()
    return clean == clean[::-1]


def main():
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


if __name__ == "__main__":
    main()
