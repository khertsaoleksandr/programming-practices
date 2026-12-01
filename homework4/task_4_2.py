number = int(input("Введіть ціле число: "))

binary_number = bin(number)
is_even = (number & 1) == 0
is_power_of_two = number > 0 and (number & (number - 1)) == 0
one_bits_count = number.bit_count()
binary_length = number.bit_length()
lowest_set_bit = number & -number
number_without_lowest_bit = number & (number - 1)
left_shift = number << 1
right_shift = number >> 1

print(f"Двійкове представлення: {binary_number}")
print(f"Число парне: {is_even}")
print(f"Число є додатним степенем двійки: {is_power_of_two}")
print(f"Кількість одиничних бітів у двійковому записі модуля числа: {one_bits_count}")
print(f"Довжина двійкового запису модуля числа: {binary_length}")
print(f"Молодший встановлений біт: {lowest_set_bit}")
print(f"Число після скидання молодшого встановленого біта: {number_without_lowest_bit}")
print(f"Зсув вліво на 1: {left_shift}")
print(f"Зсув вправо на 1: {right_shift}")
