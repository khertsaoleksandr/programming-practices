from collections import deque


def analyze_prices(prices, window_size):
    n = len(prices)
    if window_size < 1 or window_size > n:
        raise ValueError("Розмір вікна має бути від 1 до кількості цін.")

    min_indices = deque()
    max_indices = deque()
    window_sum = 0
    results = []

    for i, price in enumerate(prices):
        window_sum += price

        while min_indices and prices[min_indices[-1]] >= price:
            min_indices.pop()
        min_indices.append(i)

        while max_indices and prices[max_indices[-1]] <= price:
            max_indices.pop()
        max_indices.append(i)

        left = i - window_size + 1
        while min_indices and min_indices[0] < left:
            min_indices.popleft()
        while max_indices and max_indices[0] < left:
            max_indices.popleft()

        if left >= 0:
            minimum = prices[min_indices[0]]
            maximum = prices[max_indices[0]]
            fluctuation = maximum - minimum
            average = window_sum / window_size
            results.append((left + 1, i + 1, average, fluctuation))
            window_sum -= prices[left]

    return results


def main():
    n = int(input("Введіть кількість днів: "))
    prices = list(map(float, input("Введіть ціни через пробіл: ").split()))
    window_size = int(input("Введіть розмір вікна: "))

    if n != len(prices):
        raise ValueError("Кількість цін не відповідає введеній кількості днів.")

    results = analyze_prices(prices, window_size)

    print("Результати аналізу:")
    for start, end, average, fluctuation in results:
        print(
            f"Дні {start}-{end}: середня ціна = {average:.2f}, "
            f"коливання = {fluctuation:.2f}"
        )

    most_volatile = max(results, key=lambda item: item[3])
    print(
        f"Найбільше коливання: {most_volatile[3]:.2f} "
        f"(дні {most_volatile[0]}-{most_volatile[1]})."
    )


if __name__ == "__main__":
    main()
