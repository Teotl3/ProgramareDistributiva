# Problema 2: unique_pair_sum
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
    numbers = [1, 2, 3, 4, 3, 5, 6]
    target = 7
    print(unique_pair_sum(numbers, target))


if __name__ == "__main__":
    main()
