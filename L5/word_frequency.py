# Problema 1: word_frequency
import re


def word_frequency(text: str) -> dict[str, int]:
    tokens = re.findall(r"[a-zA-Z0-9\u00c0-\u024f]+", text.lower())
    freq: dict[str, int] = {}
    for word in tokens:
        freq[word] = freq.get(word, 0) + 1
    return freq


def main():
    text = "Ana si Maria au plecat la mare. Maria are rau de mare."
    print(word_frequency(text))


if __name__ == "__main__":
    main()
