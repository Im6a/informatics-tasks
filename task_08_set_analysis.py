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



if __name__ == "__main__":
    main()
