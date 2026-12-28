from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

@app.get("/")
def home()->dict:
    return {"Hello" : "User"}

@app.get("/data")
def fun()->dict:
     return {"Hello" : ["A","B","C","D"]}

@app.get("/users/{user_id}")
def getUserById(user_id: int):
     return {"Hello" : f"User {user_id}"}
 
@app.get("/userData")
def getUserInfo(user_id: int,name:str,):
     return {"Hello User " :  {user_id,name}} 

class Item(BaseModel):
     name:str
     price:float
     quantity:int
      
@app.post("/acceptData")
def acceptData(item : Item):
     return {"Hello User" : [item.name,item.price,item.quantity]}