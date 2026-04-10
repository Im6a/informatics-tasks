"""Задача 4. Рабочий график."""

# Тестовый номер дня недели.
day_number = 3


def main() -> None:
    """Определяет день недели и режим работы."""
    days = {
        1: "Понедельник",
        2: "Вторник",
        3: "Среда",
        4: "Четверг",
        5: "Пятница",
        6: "Суббота",
        7: "Воскресенье",
    }


    if day_number not in days:
        print("Ошибка: номер дня должен быть в диапазоне от 1 до 7.")
        return

    day_name = days[day_number]
    is_workday = day_number <= 5
    mode = "Рабочий" if is_workday else "Выходной"
    note = '8:00 - начало смены' if is_workday else 'Отдых'

    print("=== РАБОЧИЙ ГРАФИК ===")
    print(f"Номер дня: {day_number}")
    print(f"День недели: {day_name}")
    print(f"Режим: {mode}")
    print(f"Примечание: {note}")

if __name__ == "__main__":
    main()
