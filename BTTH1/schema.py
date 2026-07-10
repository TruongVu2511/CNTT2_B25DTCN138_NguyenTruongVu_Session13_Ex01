from pydantic import BaseModel, Field
from typing import Optional

class MenuItemCreate(BaseModel):
    dish_code: str
    dish_name: str = Field(..., min_length=1)
    calorie_count: int = Field(..., gt=0)
    price: float = Field(..., gt=0)
    status: str = Field(default="AVAILABLE", pattern="^(AVAILABLE|OUT_OF_STOCK)$")

class MenuItemUpdate(BaseModel):
    dish_name: Optional[str] = Field(None, min_length=1)
    calorie_count: Optional[int] = Field(None, gt=0)
    price: Optional[float] = Field(None, gt=0)
    status: Optional[str] = Field(None, pattern="^(AVAILABLE|OUT_OF_STOCK)$")

class MenuItemResponse(BaseModel):
    id: int
    dish_code: str
    dish_name: str
    calorie_count: int
    price: float
    status: str
