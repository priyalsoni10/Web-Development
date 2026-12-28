from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi import APIRouter
from models.note import Note
from config.db import conn
from schemas.note import noteEntity,notesEntity
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from bson import ObjectId
note = APIRouter()
templates = Jinja2Templates(directory="templates")



@note.get("/", response_class=HTMLResponse)
async def home(request:Request):
    # docs = conn.notes.notes.find_one({}) # ye only ek data niaklne ke leye
    docs = conn.notes.notes.find({})
    newDocs = []
    for doc in docs:
        newDocs.append({
            "id" : doc["_id"],
            "title" : doc["title"],
            "desc" : doc["desc"],
            "important":doc["important"]
        })
        # print(doc)
        # print(doc["_id"])
      
    # print(docs)
    return templates.TemplateResponse("index.html",{"request":request,"newDocs":newDocs})

@note.post("/")
async def create_item(request:Request):
    form = await request.form()
    print(form)
    formDict = dict(form)
    formDict["important"] = True if formDict.get("important") == "on" else False
    note = conn.notes.notes.insert_one(formDict)
    return {"message":"Note added successfully"}

@note.get("/delete/{id}")
async def delete_note(id: str):
    conn.notes.notes.delete_one({"_id": ObjectId(id)})
    return RedirectResponse("/", status_code=303)


@note.post("/update/{id}")
async def update_note(id: str, request: Request):
    form = await request.form()
    formDict = dict(form)

    formDict["important"] = True if formDict.get("important") == "on" else False

    conn.notes.notes.update_one(
        {"_id": ObjectId(id)},
        {"$set": formDict}
    )

    return RedirectResponse("/", status_code=303)