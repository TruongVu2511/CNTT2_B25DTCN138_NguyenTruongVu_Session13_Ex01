from fastapi import FastAPI, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from datetime import datetime

from database import engine, Base, get_db
from schema import MenuItemCreate, MenuItemUpdate, MenuItemResponse
from service import *

app = FastAPI()
Base.metadata.create_all(bind=engine)

def build_response(status_code: int, message: str, error, data, path: str):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

@app.post("/menu-items", status_code=status.HTTP_201_CREATED)
def add_item(item: MenuItemCreate, request: Request, db: Session = Depends(get_db)):
    new_item = create_menu_item(item, db)
    if new_item is None:
        raise HTTPException(
            status_code=400,
            detail=build_response(400, "Mã món ăn đã tồn tại hoặc lỗi DB", "Bad Request", None, str(request.url))
        )
    item_response = MenuItemResponse(
        id=new_item.id,
        dish_code=new_item.dish_code,
        dish_name=new_item.dish_name,
        calorie_count=new_item.calorie_count,
        price=new_item.price,
        status=new_item.status
    )
    return build_response(201, "Thêm món ăn thành công", None, item_response, str(request.url))

@app.get("/menu-items")
def list_items(request: Request, db: Session = Depends(get_db)):
    items = get_all_items(db)
    items_response = [
        MenuItemResponse(
            id=i.id,
            dish_code=i.dish_code,
            dish_name=i.dish_name,
            calorie_count=i.calorie_count,
            price=i.price,
            status=i.status
        )
        for i in items
    ]
    return build_response(200, "Danh sách món ăn", None, items_response, str(request.url))

@app.get("/menu-items/{item_id}")
def get_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    item = get_item_by_id(item_id, db)
    if not item:
        raise HTTPException(
            status_code=404,
            detail=build_response(404, "Menu item not found", "Not Found", None, str(request.url))
        )
    item_response = MenuItemResponse(
        id=item.id,
        dish_code=item.dish_code,
        dish_name=item.dish_name,
        calorie_count=item.calorie_count,
        price=item.price,
        status=item.status
    )
    return build_response(200, "Chi tiết món ăn", None, item_response, str(request.url))

@app.put("/menu-items/{item_id}")
def update_item(item_id: int, update_data: MenuItemUpdate, request: Request, db: Session = Depends(get_db)):
    updated = update_menu_item(item_id, update_data, db)
    if updated is None:
        raise HTTPException(
            status_code=404,
            detail=build_response(404, "Menu item not found", "Not Found", None, str(request.url))
        )
    if updated is False:
        raise HTTPException(
            status_code=500,
            detail=build_response(500, "Database error", "Internal Server Error", None, str(request.url))
        )
    item_response = MenuItemResponse(
        id=updated.id,
        dish_code=updated.dish_code,
        dish_name=updated.dish_name,
        calorie_count=updated.calorie_count,
        price=updated.price,
        status=updated.status
    )
    return build_response(200, "Cập nhật món ăn thành công", None, item_response, str(request.url))

@app.delete("/menu-items/{item_id}")
def delete_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    deleted = delete_menu_item(item_id, db)
    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail=build_response(404, "Menu item not found", "Not Found", None, str(request.url))
        )
    if deleted is False:
        raise HTTPException(
            status_code=500,
            detail=build_response(500, "Database error", "Internal Server Error", None, str(request.url))
        )
    return build_response(200, "Xóa món ăn thành công", None, None, str(request.url))
