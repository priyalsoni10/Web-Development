from fastapi import FastAPI
# from .models import Menu
from models import  Menu ,Order 
  

app = FastAPI()
menuList = []
orders =[]
@app.get("/")
def root()-> dict:
    return {"message" : "Server is up and Running...."}

@app.get("/api/menu/all")
def allMenu()-> dict:
    return {"allItems":menuList}

@app.get("/api/menu/{id}")
def menu(id:int):
    item = [item for item in menuList if item["id"] == id][0]
    if not item:
        return {"message": "Item not found"}
    return {"item":item}

@app.post("/api/menu/add")
def addItem(m:Menu)-> dict:
    menuList.append(m.dict())
    return {"message": "Item Added Successfully"}

@app.post("/api/order/addOrder")
def addOrder(o:Order):
  orders.append(o.dict())
  return {"message": "Order added Successfully"}

@app.get("/apo/order/all")
def allOrders():
    return{"allOrders":orders}






