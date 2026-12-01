binary_number = input("Введіть 4-бітне двійкове число: ").strip()

if len(binary_number) != 4 or any(bit not in "01" for bit in binary_number):
    print("Помилка: потрібно ввести рівно 4 двійкові цифри (0 або 1).")
else:
    decimal_number = 0

    for bit in binary_number:
        decimal_number = decimal_number * 2 + int(bit)

    print(f"Десяткове значення: {decimal_number}")
