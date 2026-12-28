from fastapi import FastAPI,Response,Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates= Jinja2Templates(directory="templates")

conn =  MongoClient("mongodb+srv://priyalsoni10:jairanchod@mongolearning.f4dxufx.mongodb.net")

@app.get("/", response_class=HTMLResponse)
async def home(request:Request):
    # docs = conn.notes.notes.find_one({}) # ye only ek data niaklne ke leye
    docs = conn.notes.notes.find({})
    newDocs = []
    for doc in docs:
        newDocs.append({
            "id" : doc["_id"],
            "note" : doc["note"]
        })
        # print(doc)
        # print(doc["_id"])
      
    # print(docs)
    return templates.TemplateResponse("index.html",{"request":request,"newDocs":newDocs})
