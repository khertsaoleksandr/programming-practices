text = input("Введіть рядок: ")

left = 0
right = len(text) - 1
is_palindrome = True

while left < right:
    left_code = ord(text[left])
    right_code = ord(text[right])

    if 65 <= left_code <= 90:
        left_code += 32

    if 65 <= right_code <= 90:
        right_code += 32

    if left_code != right_code:
        is_palindrome = False
        break

    left += 1
    right -= 1

print(f"Рядок є паліндромом без урахування регістру: {is_palindrome}")
