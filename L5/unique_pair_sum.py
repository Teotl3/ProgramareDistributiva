def unique_pair_sum(numbers: list[int], target: int) -> set[tuple[int, int]]:
    pairs: set[tuple[int, int]] = set()
    seen: set[int] = set()

    for num in numbers:
        complement = target - num
        if complement in seen:
            a, b = min(num, complement), max(num, complement)
            pairs.add((a, b))
        seen.add(num)

    return pairs


def main():
    while True:
        raw_nums = input("\nIntrodu numere separate prin virgula (sau Enter pt [1, 2, 3, 4, 3, 5, 6]): ").strip()
        if not raw_nums:
            numbers = [1, 2, 3, 4, 3, 5, 6]
        else:
            numbers = [int(x.strip()) for x in raw_nums.split(",") if x.strip()]

        raw_target = input("Introdu valoarea tinta (sau Enter pt 7): ").strip()
        target = int(raw_target) if raw_target else 7

        print(unique_pair_sum(numbers, target))

        if input("\nDoriti sa continuati? (da/nu): ").strip().lower() in ("nu", "n"):
            break


if __name__ == "__main__":
    main()
