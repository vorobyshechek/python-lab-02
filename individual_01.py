if __name__ == "__main__":
    exams = int(input("Число экзаменов (0–20): "))

    if 11 <= exams % 100 <= 14:
        word = "экзаменов"
    elif exams % 10 == 1:
        word = "экзамен"
    elif 2 <= exams % 10 <= 4:
        word = "экзамена"
    else:
        word = "экзаменов"

    print(f"Мы успешно сдали {exams} {word}")
