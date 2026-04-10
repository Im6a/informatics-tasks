"""Задача 7. Прайс-лист материалов."""

# Тестовый словарь цен.
prices = {
    "Кирпич": 12.50,
    "Цемент": 450.00,
    "Песок": 800.00,
    "Щебень": 1350.00,
    "Арматура": 48000.00,
}

new_materials = {
    "Бетон": 4200.00,
    "Гипсокартон": 390.00,
}

material_to_raise = "Цемент"
material_to_delete = "Песок"
raise_percent = 10


def main() -> None:
    """Показывает базовые операции со словарём и считает среднюю цену."""
    price_list = prices.copy()

    print("=== ПРАЙС-ЛИСТ МАТЕРИАЛОВ ===")
    print(f"Исходный словарь: {price_list}")

    # Добавляем новые материалы.
    price_list.update(new_materials)

    # Повышаем цену одного материала на заданный процент.
    old_price = price_list[material_to_raise]
    new_price = old_price * (1 + raise_percent / 100)
    price_list[material_to_raise] = round(new_price, 2)

    # Удаляем один материал.
    removed_price = price_list.pop(material_to_delete)

    average_price = sum(price_list.values()) / len(price_list)

    print("-" * 36)
    print(f"Добавлены материалы: {new_materials}")
    print(
        f"Цена '{material_to_raise}' изменена: {old_price:.2f} -> "
        f"{price_list[material_to_raise]:.2f} руб"
    )
    print(f"Удалён материал: {material_to_delete} ({removed_price:.2f} руб)")
    print(f"Итоговый словарь: {price_list}")
    print(f"Средняя цена: {average_price:.2f} руб")


if __name__ == "__main__":
    main()
