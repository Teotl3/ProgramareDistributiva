import re


def inverted_index(documents: list[str]) -> dict[str, set[int]]:
    index: dict[str, set[int]] = {}
    for doc_id, doc in enumerate(documents):
        # Pastreaza cuvintele (inclusiv cratima din mijlocul cuvantului, ex. s-au) si ignora punctuatia
        words = re.findall(r"[a-zA-Z0-9\u00c0-\u024f]+(?:-[a-zA-Z0-9\u00c0-\u024f]+)*", doc.lower())
        for word in words:
            index.setdefault(word, set()).add(doc_id)
    return index


def main():
    while True:
        print("\nIntrodu documentele pe cate o linie (linie goala pentru a termina, sau Enter direct pt exemplul din lab):")
        docs: list[str] = []
        while True:
            line = input().strip()
            if not line:
                break
            docs.append(line)

        if not docs:
            docs = [
                "pisica a stat pe covor",
                "cainele a stat în ceaţă",
                "pisica și câinele s-au jucat împreună",
            ]

        print(inverted_index(docs))

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
