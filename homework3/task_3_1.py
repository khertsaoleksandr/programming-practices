import math

EPSILON = 1e-9

try:
    items_count = int(input("Введіть кількість товарів: "))

    if items_count <= 0:
        print("Помилка: кількість товарів повинна бути додатною.")
    else:
        calculated_total = 0.0
        valid_input = True

        for index in range(1, items_count + 1):
            price = float(input(f"Введіть вартість товару {index}: "))
            if not math.isfinite(price) or price < 0:
                print("Помилка: вартість повинна бути невід'ємним скінченним числом.")
                valid_input = False
                break
            calculated_total += price

        if valid_input:
            receipt_total = float(input("Введіть суму, зазначену в чеку: "))

            if not math.isfinite(receipt_total) or receipt_total < 0:
                print("Помилка: сума в чеку повинна бути невід'ємним скінченним числом.")
            else:
                difference = abs(calculated_total - receipt_total)
                print(f"Обчислена сума: {calculated_total:.10f}")
                print(f"Сума в чеку: {receipt_total:.10f}")

                if difference <= EPSILON:
                    print("Суми збігаються з урахуванням епсилон-допуску.")
                else:
                    print(f"Помилка: суми не збігаються. Різниця: {difference:.10f}")

except ValueError:
    print("Помилка: введіть коректне числове значення.")
