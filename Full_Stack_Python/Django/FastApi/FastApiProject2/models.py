from pydantic import BaseModel
class Menu(BaseModel):
    id:int
    name:str
    price:float
    description:str
    image:str

class Order(BaseModel) :
    orderId:int
    item:int
    qty:int

