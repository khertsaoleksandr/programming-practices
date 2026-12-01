numbers_input = input("Введіть цілі числа через пробіл: ").strip()

try:
    numbers = [int(value) for value in numbers_input.split()]

    if not numbers:
        print("Помилка: список не може бути порожнім.")
    else:
        count = 0
        total = 0
        minimum = None
        maximum = None
        positive_count = 0
        negative_count = 0
        zero_count = 0
        even_count = 0
        odd_count = 0

        for number in numbers:
            if count == 0:
                minimum = number
                maximum = number
            else:
                if number < minimum:
                    minimum = number
                if number > maximum:
                    maximum = number

            total += number
            count += 1

            if number > 0:
                positive_count += 1
            elif number < 0:
                negative_count += 1
            else:
                zero_count += 1

            if number % 2 == 0:
                even_count += 1
            else:
                odd_count += 1

        average = total / count

        print(f"Кількість елементів: {count}")
        print(f"Сума: {total}")
        print(f"Мінімум: {minimum}")
        print(f"Максимум: {maximum}")
        print(f"Середнє арифметичне: {average}")
        print(f"Додатних чисел: {positive_count}")
        print(f"Від'ємних чисел: {negative_count}")
        print(f"Нулів: {zero_count}")
        print(f"Парних чисел: {even_count}")
        print(f"Непарних чисел: {odd_count}")

except ValueError:
    print("Помилка: введіть лише цілі числа, розділені пробілами.")
