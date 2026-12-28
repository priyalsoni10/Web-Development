from sqlalchemy.orm import Session
import models
import schemas

def get_all_menu(db: Session):
    return db.query(models.MenuDB).all()

def get_menu_by_id(db: Session,menu_id:int):
    return db.query(models.MenuDB).filter(models.MenuDB.id == menu_id).first()

def create_menu( 
        db:Session,
        menu: schemas.MenuItem):
    new_menu = models.MenuDB(
        name = menu.name,
        price =  menu.price,
        description = menu.description,
        image = menu.image
    )

    db.add(new_menu)
    db.commit()
    db.refresh(new_menu)
    return new_menu

def create_order(
        db: Session,
        order: schemas.OrderCreate):

    # phone ya email required
    if not order.customer_phone and not order.customer_email:
        return {
            "message": "Please provide phone number or email"
        }

    total_price = 0

    # create main order
    new_order = models.OrderDB(

        customer_name = order.customer_name,

        customer_phone = order.customer_phone,

        customer_email = order.customer_email,

        total_price = 0
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    # multiple items loop
    for item in order.items:

        menu_item = db.query(models.MenuDB).filter(
            models.MenuDB.name == item.item_name
        ).first()

        if not menu_item:
            continue

        item_total = menu_item.price * item.quantity

        total_price += item_total

        new_item = models.OrderItemDB(

            order_id = new_order.id,

            item_name = item.item_name,

            quantity = item.quantity,

            price = menu_item.price,

            item_total = item_total
        )

        db.add(new_item)

    # update final total (use setattr to satisfy static type checkers)
    setattr(new_order, "total_price", total_price)

    db.commit()
    db.refresh(new_order)

    return new_order


def update_order_status(
    db: Session,
    order_id: int,
    status: str
):

    order = db.query(models.OrderDB).filter(
        models.OrderDB.id == order_id
    ).first()

    if not order:
        return {
            "message": "Order not found"
        }

    valid_status = [
        "Pending",
        "Preparing",
        "Delivered",
        "Cancelled"
    ]

    if status not in valid_status:
        return {
            "message": "Invalid status"
        }

    setattr(order, "status", status)

    db.commit()

    db.refresh(order)

    return order

def get_bill_by_order_id(db: Session, order_id: int):
    bill = db.query(models.BillDB).filter(
        models.BillDB.order_id == order_id
    ).first()

    return bill   

def get_all_orders(
    db: Session
):
    return db.query(models.OrderDB).all()