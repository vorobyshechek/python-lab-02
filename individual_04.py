import math
import sys


if __name__ == "__main__":
    x = float(input("x (от 0.5 до 1.5): "))
    if not 0.5 <= x <= 1.5:
        print("Ошибка: требуется 0.5 <= x <= 1.5", file=sys.stderr)
        sys.exit(1)

    z = 1 - x
    eps = 1e-10
    max_terms = 1000
    k = 1
    term = z
    total = term

    while abs(term) > eps:
        if k >= max_terms:
            print("Превышен предел числа членов ряда", file=sys.stderr)
            sys.exit(1)
        term *= z * k ** 2 / (k + 1) ** 2
        k += 1
        total += term

    direct_terms = []
    for index in range(1, 51):
        direct_terms.append(z ** index / index ** 2)
    reference = math.fsum(direct_terms)
    difference = abs(total - reference)

    print(f"Li2(1 - x): {total:.10f}")
    print(f"Членов ряда: {k}")
    print(f"Оценка остатка ряда: {abs(term):.3e}")
    print(f"Прямая сумма 50 членов: {reference:.12f}")
    print(f"Расхождение: {difference:.3e}")
