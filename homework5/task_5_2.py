numbers_input = input("Введіть елементи списку через пробіл: ").strip()

try:
    numbers = [int(value) for value in numbers_input.split()]

    print(f"Початковий список: {numbers}")

    left = 0
    right = len(numbers) - 1

    while left < right:
        numbers[left], numbers[right] = numbers[right], numbers[left]
        left += 1
        right -= 1

    print(f"Перевернутий список: {numbers}")

except ValueError:
    print("Помилка: введіть лише цілі числа, розділені пробілами.")
