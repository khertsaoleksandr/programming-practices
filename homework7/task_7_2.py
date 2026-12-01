try:
    n = int(input("Введіть номер числа Фібоначчі (N): "))

    if n < 0:
        print("Помилка: N має бути невід'ємним.")
    else:
        previous = 0
        current = 1
        index = 0

        while index < n:
            previous, current = current, previous + current
            index += 1

        print(f"Число Фібоначчі F({n}) = {previous}")

except ValueError:
    print("Помилка: введіть ціле число.")
