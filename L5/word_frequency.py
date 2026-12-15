import re


def word_frequency(text: str) -> dict[str, int]:
    # Pastreaza literele si cifrele (inclusiv diacritice) si ignora punctuatia
    tokens = re.findall(r"[a-zA-Z0-9\u00c0-\u024f]+", text.lower())
    freq: dict[str, int] = {}
    for word in tokens:
        freq[word] = freq.get(word, 0) + 1
    return freq


def main():
    while True:
        text = input("\nIntrodu un text (sau Enter pentru exemplul din laborator): ").strip()
        if not text:
            text = "Ana si Maria au plecat la mare. Maria are rau de mare."
        print(word_frequency(text))

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
