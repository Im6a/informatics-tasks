"""Задача 2. Параметры помещения."""

# Тестовые размеры помещения.
length = 6.40  # длина, м
width = 4.20   # ширина, м
height = 2.80  # высота, м
paint_price_per_m2 = 125.0  # стоимость покраски, руб/м²


def main() -> None:
    """Рассчитывает площадь пола, площадь стен, объём и стоимость покраски."""
    floor_area = length * width
    wall_area = 2 * (length + width) * height
    volume = length * width * height
    paint_cost = wall_area * paint_price_per_m2

    print("=== ПАРАМЕТРЫ ПОМЕЩЕНИЯ ===")
    print(f"Длина: {length:.2f} м")
    print(f"Ширина: {width:.2f} м")
    print(f"Высота: {height:.2f} м")
    print("-" * 36)
    print(f"Площадь пола: {floor_area:.2f} м²")
    print(f"Площадь стен: {wall_area:.2f} м²")
    print(f"Объём помещения: {volume:.2f} м³")
    print(f"Стоимость покраски: {paint_cost:.2f} руб")


if __name__ == "__main__":
    main()
