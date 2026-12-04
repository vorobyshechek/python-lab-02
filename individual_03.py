if __name__ == "__main__":
    found = False
    print("Подходящие двузначные числа:")
    for number in range(10, 100):
        digit_sum = number // 10 + number % 10
        candidate = digit_sum + digit_sum ** 2
        if candidate == number:
            print(number)
            found = True

    if not found:
        print("Нет подходящих значений")
