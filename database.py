import sqlite3


def get_connection():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    return cursor


def get_categories():
    cursor = get_connection()
    categories = cursor.execute("SELECT id, name FROM categories").fetchall()
    return categories


def get_products_from_category(category: int):
    cursor = get_connection()
    products = cursor.execute(
        "SELECT id, name FROM products WHERE id_category=?", (category,)
    ).fetchall()
    return products
