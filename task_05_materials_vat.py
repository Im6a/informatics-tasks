"""Задача 5. Калькулятор скидки."""

# Тестовые данные покупки.
price = 850.0
quantity = 7


def get_discount_rate(total_cost: float) -> float:
    """Возвращает процент скидки в виде десятичной дроби."""
    if total_cost < 1000:
        return 0.00
    if total_cost <= 5000:
        return 0.05
    return 0.10


def main() -> None:
    """Рассчитывает стоимость покупки с прогрессивной скидкой."""
    total_cost = price * quantity
    discount_rate = get_discount_rate(total_cost)
    discount_value = total_cost * discount_rate
    final_cost = total_cost - discount_value




if __name__ == "__main__":
    main()
