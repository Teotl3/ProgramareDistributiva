# Problema 3: inverted_index
import re


def inverted_index(documents: list[str]) -> dict[str, set[int]]:
    index: dict[str, set[int]] = {}
    for doc_id, doc in enumerate(documents):
        words = re.findall(r"[a-zA-Z0-9\u00c0-\u024f]+(?:-[a-zA-Z0-9\u00c0-\u024f]+)*", doc.lower())
        for word in words:
            index.setdefault(word, set()).add(doc_id)
    return index


def main():
    documents = [
        "pisica a stat pe covor",
        "cainele a stat în ceaţă",
        "pisica și câinele s-au jucat împreună",
    ]
    print(inverted_index(documents))


if __name__ == "__main__":
    main()
