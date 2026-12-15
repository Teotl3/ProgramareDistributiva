# Palindrome Checker
def is_palindrome(word: str):
    if not word.isalpha():
        return None
    clean = word.lower()
    return clean == clean[::-1]


def main():
    word = input("Introdu un cuvant: ").strip()
    rez = is_palindrome(word)
    if rez is None:
        print("Eroare! Introdu doar litere.")
    elif rez:
        print(f"Cuvantul '{word}' este palindrom.")
    else:
        print(f"Cuvantul '{word}' NU este palindrom.")


if __name__ == "__main__":
    main()
