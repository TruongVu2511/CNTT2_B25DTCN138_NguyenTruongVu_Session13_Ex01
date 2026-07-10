from sqlalchemy.orm import Session
from models import MenuItem
from schema import MenuItemCreate, MenuItemUpdate

def create_menu_item(item: MenuItemCreate, db: Session):
    new_item = MenuItem(
        dish_code=item.dish_code,
        dish_name=item.dish_name,
        calorie_count=item.calorie_count,
        price=item.price,
        status=item.status
    )
    try:
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return new_item
    except Exception:
        db.rollback()
        return None

def get_all_items(db: Session):
    return db.query(MenuItem).all()

def get_item_by_id(item_id: int, db: Session):
    return db.query(MenuItem).filter(MenuItem.id == item_id).first()

def update_menu_item(item_id: int, update_data: MenuItemUpdate, db: Session):
    item = get_item_by_id(item_id, db)
    if not item:
        return None

    if update_data.dish_name is not None:
        item.dish_name = update_data.dish_name
    if update_data.calorie_count is not None:
        item.calorie_count = update_data.calorie_count
    if update_data.price is not None:
        item.price = update_data.price
    if update_data.status is not None:
        item.status = update_data.status

    try:
        db.commit()
        db.refresh(item)
        return item
    except Exception:
        db.rollback()
        return False

def delete_menu_item(item_id: int, db: Session):
    item = get_item_by_id(item_id, db)
    if not item:
        return None
    try:
        db.delete(item)
        db.commit()
        return True
    except Exception:
        db.rollback()
        return False
