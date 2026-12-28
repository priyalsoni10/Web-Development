from pydantic import BaseModel
from typing import List, Optional


class MenuItem(BaseModel):
    name: str
    price: float
    description: str
    image: str

class MenuItemResponse(MenuItem):
    id: int

    class Config: # object to json conversion ho rha h
       from_attributes = True
    
class OrderItemData(BaseModel):

    item_name: str

    quantity: int


class OrderCreate(BaseModel):

    customer_name: str

    customer_phone: Optional[str] = None

    customer_email: Optional[str] = None

    items: List[OrderItemData]


class OrderResponse(BaseModel):

    id: int

    customer_name: str

    customer_phone: Optional[str]

    customer_email: Optional[str]

    total_price: float

    status: str


class PaymentRequest(BaseModel):
    payment_method: str 

class Config:
        from_attributes = True    
