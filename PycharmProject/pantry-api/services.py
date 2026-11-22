from schemas import ItemCreate, ItemResponse
from datetime import date, timedelta
from database import init_db, add_item, get_all_items, delete_item

def get_expiring_items(days: int = 3) -> list[ItemResponse]:
    cutoff_date = date.today() + timedelta(days=days)
    items = get_all_items()
    soon_expiring_items = []
    for item in items:
        if item.expiry_date <= cutoff_date:
            soon_expiring_items.append(item)
    return soon_expiring_items
