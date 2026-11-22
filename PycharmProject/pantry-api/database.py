import sqlite3
from schemas import ItemCreate, ItemResponse

DB_NAME = 'pantry.db'

def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                quantity REAL NOT NULL,
                unit TEXT NOT NULL,
                expiry_date TEXT NOT NULL
            )
        """)

def add_item(item: ItemCreate) -> ItemResponse:
    with get_connection() as conn:
        cursor = conn.execute(
            """
            Insert INTO items (name, quantity, unit, expiry_date)
            VALUES (?, ?, ?, ?)
            """,
            (item.name, item.quantity, item.unit, item.expiry_date.isoformat())
        )
        return ItemResponse(id=cursor.lastrowid, **item.model_dump())

def get_all_items() -> list[ItemResponse]:
    with get_connection() as conn:
        cursor = conn.execute("SELECT * FROM items ORDER BY expiry_date ASC")
        return [ItemResponse(**dict(row)) for row in cursor.fetchall()]

def delete_item(item_id: int) -> bool:
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM items WHERE id = ?", (item_id,))
    return cursor.rowcount > 0