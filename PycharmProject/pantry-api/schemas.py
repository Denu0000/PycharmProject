from datetime import date
from pydantic import BaseModel, Field

class ItemBase(BaseModel):
    name: str = Field(min_length=1)
    quantity: float = Field(gt=0)
    unit: str = Field(min_length=1)
    expiry_date: date

class ItemCreate(ItemBase):
    pass

class ItemResponse(ItemBase):
    id: int

class RecipeSuggestion