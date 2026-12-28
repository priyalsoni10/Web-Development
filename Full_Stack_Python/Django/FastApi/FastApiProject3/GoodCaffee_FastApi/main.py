from fastapi import FastAPI , Depends
from sqlalchemy.orm import Session
import models
import database
import schemas
from schemas import PaymentRequest
import crud

from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)
app = FastAPI()

def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()
    

@app.get("/")  
def root():
    return{"message":"Server is up and running"} 


@app.get("/api/menu/all")
def get_menu(db: Session = Depends(get_db)):
    return crud.get_all_menu(db)

@app.get("/api/menu/{id}")
def get_single_menu(
    id:int ,
    db: Session = Depends(get_db)):
    item = crud.get_menu_by_id(db, id)
    if not item:
        return {"message": "Menu item not found"}
    return item

@app.post("/api/menu/add")
def add_menu(
    menu:schemas.MenuItem, 
    db: Session = Depends(get_db)
):
    return crud.create_menu(db, menu)

@app.post("/api/order/add")
def add_order(
    order: schemas.OrderCreate,
    db: Session = Depends(get_db)
):
    return crud.create_order(db, order)

@app.get("/api/orders/all")
def get_orders(
    db: Session = Depends(get_db)
):
    return crud.get_all_orders(db)

@app.put("/api/order/status/{order_id}")
def change_status(
    order_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    return crud.update_order_status(
        db,
        order_id,
        status
    )

@app.get("/api/bill/{order_id}")
def get_bill(order_id: int, db: Session = Depends(get_db)):

    bill = crud.get_bill_by_order_id(db, order_id)

    if not bill:
        return {"error": "Bill not found for this order_id"}

    return {
        "bill_id": bill.id,
        "order_id": bill.order_id,
        "subtotal": bill.subtotal,
        "gst": bill.gst,
        "delivery_charge": bill.delivery_charge,
        "final_amount": bill.final_amount,
        "payment_status": bill.payment_status,
        "payment_method": bill.payment_method
    }

@app.put("/api/pay/{bill_id}")
def make_payment(
    bill_id: int,
    data: PaymentRequest,
    db: Session = Depends(get_db)
):

    bill = db.query(models.BillDB).filter(
        models.BillDB.id == bill_id
    ).first()

    if not bill:
        return {"error": "Bill not found"}

    
    bill.payment_method = data.payment_method
    bill.payment_status = "Paid"

    db.commit()
    db.refresh(bill)

    return {
        "message": "Payment successful",
        "bill_id": bill.id,
        "payment_method": bill.payment_method,
        "status": bill.payment_status
    }