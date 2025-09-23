def extract_category_id(data: str) -> int:
    """Извлекает ID категории из callback-данных."""
    if ":" in data:
        try:
            return int(data[data.index(":") + 1 :])
        except ValueError:
            return None
    return None


def format_products(products: list) -> str:
    """Форматирует список продуктов в строку для отправки."""
    if not products:
        return "Продукты в этой категории отсутствуют."
    return "\n".join(product[1] for product in products)
