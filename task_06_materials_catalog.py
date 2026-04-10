"""Задача 6. Каталог материалов."""

# Тестовые данные.
materials = ["Кирпич", "Цемент", "Песок", "Щебень", "Арматура"]
new_material_1 = "Гипсокартон"
new_material_2 = "Керамзит"


def main() -> None:
    """Показывает базовые операции со списком материалов."""
    catalog = materials.copy()

    print("=== КАТАЛОГ МАТЕРИАЛОВ ===")
    print(f"Исходный список: {catalog}")
    print(f"Первый элемент: {catalog[0]}")
    print(f"Последний элемент: {catalog[-1]}")
    print(f"Средние элементы: {catalog[1:-1]}")

    # Добавляем два новых материала в конец списка.
    catalog.append(new_material_1)
    catalog.append(new_material_2)

    # Удаляем второй элемент по условию задачи.
    removed_item = catalog.pop(1)

    print("-" * 36)
    print(f"Добавлены материалы: {new_material_1}, {new_material_2}")
    print(f"Удалён второй элемент: {removed_item}")
    print(f"Итоговый список: {catalog}")
    print(f"Длина списка: {len(catalog)}")


if __name__ == "__main__":
    main()
