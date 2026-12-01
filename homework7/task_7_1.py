try:
    number = int(input("Введіть число для таблиці множення: "))

    print(f"Таблиця множення для числа {number}:")
    print("-" * 24)

    for multiplier in range(1, 11):
        product = number * multiplier
        print(f"{number:>4} x {multiplier:>2} = {product:>6}")

    print("-" * 24)

except ValueError:
    print("Помилка: потрібно ввести ціле число.")
