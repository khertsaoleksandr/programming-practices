def build_prefix_sums(consumption):
    prefix = [0]
    for value in consumption:
        prefix.append(prefix[-1] + value)
    return prefix


def range_sum(prefix, left, right):
    if left < 1 or right >= len(prefix) or left > right:
        raise ValueError("Некоректні межі інтервалу.")
    return prefix[right] - prefix[left - 1]


def main():
    n = int(input("Введіть кількість вимірювань: "))
    consumption = list(map(float, input("Введіть значення енергоспоживання через пробіл: ").split()))

    if n != len(consumption):
        raise ValueError("Кількість значень не відповідає введеній кількості вимірювань.")

    prefix = build_prefix_sums(consumption)
    q = int(input("Введіть кількість запитів: "))

    for query_number in range(1, q + 1):
        left, right = map(int, input(f"Запит {query_number} (ліва та права межі): ").split())
        total = range_sum(prefix, left, right)
        print(f"Енергоспоживання на відрізку {left}-{right}: {total:g}")


if __name__ == "__main__":
    main()
