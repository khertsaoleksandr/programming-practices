import math

EPSILON = 1e-12

try:
    a = float(input("Введіть довжину першої сторони: "))
    b = float(input("Введіть довжину другої сторони: "))
    c = float(input("Введіть довжину третьої сторони: "))

    if not all(math.isfinite(side) for side in (a, b, c)):
        print("Помилка: довжини сторін повинні бути скінченними числами.")
    elif a <= 0 or b <= 0 or c <= 0:
        print("Помилка: довжини сторін повинні бути додатними.")
    elif a + b <= c or a + c <= b or b + c <= a:
        print("Помилка: такі сторони не утворюють трикутник.")
    else:
        semiperimeter = (a + b + c) / 2
        radicand = (
            semiperimeter
            * (semiperimeter - a)
            * (semiperimeter - b)
            * (semiperimeter - c)
        )
        tolerance = EPSILON * max(1.0, semiperimeter ** 4)

        if radicand < 0:
            if abs(radicand) <= tolerance:
                radicand = 0.0
            else:
                print("Помилка: підкореневий вираз від'ємний.")
                raise SystemExit

        area = math.sqrt(radicand)
        print(f"Півпериметр трикутника: {semiperimeter:.10g}")
        print(f"Площа трикутника: {area:.10g}")

except ValueError:
    print("Помилка: введіть коректні числові значення.")
