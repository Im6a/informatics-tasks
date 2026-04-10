"""Задача 1. Цифровой паспорт строительного объекта."""

# Объявляение переменных
student_name = "Байдин Арсений Игоревич"
group_number = "3150801/10102"
project_name = "ЖК Солнечный берег"
floors = 16
height = 52.8
is_residential = True
construction_year = 2024



def main() -> None:
    """Выводит паспорт строительного объекта в человеко-читаемом виде."""
    building_type = "Жилой" if is_residential else "Нежилой"

    print("=== ПАСПОРТ СТРОИТЕЛЬНОГО ОБЪЕКТА ===")
    print(f"Составитель: {student_name}")
    print(f"Группа: {group_number}")
    print()
    print(f"Объект: {project_name}")
    print(f"Этажность: {floors} этажей")
    print(f"Высота: {height:.1f} м")
    print(f"Тип: {building_type}")
    print(f"Год постройки: {construction_year}")


if __name__ == "__main__":
    main()

# Где находится объект:
# г. Санкт-Петербург, Приморский район, 3.
#
# Почему выбран именно он:
# В качестве примера взят современный жилой объект, потому что для него удобно
# показать этажность, высоту и тип здания.