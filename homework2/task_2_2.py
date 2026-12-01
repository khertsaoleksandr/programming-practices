number_text = input("Введіть трицифрове ціле число: ").strip()

try:
    number = int(number_text)

    if not 100 <= abs(number) <= 999:
        print("Помилка: число повинно бути трицифровим.")
    else:
        sign = -1 if number < 0 else 1
        number = abs(number)

        reversed_number = (
            number % 10 * 100
            + number // 10 % 10 * 10
            + number // 100
        )

        print(f"Число у зворотному порядку: {sign * reversed_number}")

except ValueError:
    print("Помилка: введіть ціле число.")
