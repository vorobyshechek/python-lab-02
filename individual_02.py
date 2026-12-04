if __name__ == "__main__":
    a1 = int(input("a1: "))
    b1 = int(input("b1: "))
    c1 = int(input("c1: "))
    a2 = int(input("a2: "))
    b2 = int(input("b2: "))
    c2 = int(input("c2: "))

    determinant = a1 * b2 - a2 * b1
    dx = b1 * c2 - b2 * c1
    dy = a2 * c1 - a1 * c2

    if a1 == b1 == 0 and a2 == b2 == 0:
        print("Оба уравнения не задают прямую")
    elif a1 == b1 == 0:
        print("Первое уравнение не задаёт прямую")
    elif a2 == b2 == 0:
        print("Второе уравнение не задаёт прямую")
    elif determinant != 0:
        x = dx / determinant if dx != 0 else 0.0
        y = dy / determinant if dy != 0 else 0.0
        print(f"Точка пересечения: x = {x:.6f}, y = {y:.6f}")
    elif dx == dy == 0:
        print("Прямые совпадают")
    else:
        print("Прямые параллельны")
