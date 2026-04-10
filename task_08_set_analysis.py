"""Задача 8. Анализ заказов."""

# Тестовые наборы материалов трёх подрядчиков.
contractor_1 = {"Кирпич", "Цемент", "Песок", "Арматура", "Бетон"}
contractor_2 = {"Цемент", "Песок", "Щебень", "Бетон", "Плитка"}
contractor_3 = {"Цемент", "Гипсокартон", "Песок", "Плитка", "Краска"}


def main() -> None:
    """Анализирует пересечения и различия между тремя множествами."""
    all_unique = contractor_1 | contractor_2 | contractor_3
    common_for_all = contractor_1 & contractor_2 & contractor_3
    only_first = contractor_1 - contractor_2 - contractor_3

    # Ищем позиции, которые встречаются ровно у двух подрядчиков.
    exactly_two = set()
    for material in all_unique:
        count = sum(
            material in contractor
            for contractor in (contractor_1, contractor_2, contractor_3)
        )
        if count == 2:
            exactly_two.add(material)
    print("=== АНАЛИЗ ЗАКАЗОВ ===")
    print(f"Подрядчик 1: {sorted(contractor_1)}")
    print(f"Подрядчик 2: {sorted(contractor_2)}")
    print(f"Подрядчик 3: {sorted(contractor_3)}")
    print("-" * 36)
    print(f"Все уникальные материалы: {sorted(all_unique)}")
    print(f"Общие для всех: {sorted(common_for_all)}")
    print(f"Только у первого: {sorted(only_first)}")
    print(f"Ровно у двух: {sorted(exactly_two)}")



if __name__ == "__main__":
    main()
