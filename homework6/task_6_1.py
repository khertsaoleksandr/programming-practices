text = input("Введіть рядок: ")

uppercase_count = 0
lowercase_count = 0
digit_count = 0
whitespace_count = 0
other_ascii_count = 0
non_ascii_count = 0

for char in text:
    code = ord(char)

    if 65 <= code <= 90:
        uppercase_count += 1
    elif 97 <= code <= 122:
        lowercase_count += 1
    elif 48 <= code <= 57:
        digit_count += 1
    elif code in (9, 10, 11, 12, 13, 32):
        whitespace_count += 1
    elif code <= 127:
        other_ascii_count += 1
    else:
        non_ascii_count += 1

print(f"Великі латинські літери: {uppercase_count}")
print(f"Малі латинські літери: {lowercase_count}")
print(f"Цифри: {digit_count}")
print(f"Пробільні символи ASCII: {whitespace_count}")
print(f"Інші символи ASCII: {other_ascii_count}")
print(f"Символи поза ASCII: {non_ascii_count}")
