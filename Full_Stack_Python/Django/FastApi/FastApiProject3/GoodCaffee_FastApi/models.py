from sqlalchemy import Column, Integer, String, Float,ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from typing import Optional

class MenuDB(Base):
    __tablename__ = "menu"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    description = Column(String(500), nullable=True)
    image = Column(String(500))

class OrderDB(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True, index=True)

    customer_name = Column(String(100), nullable=False)

    customer_phone = Column(String(15))

    customer_email = Column(String(100))

    total_price = Column(Float, default=0)

    status = Column(String(50), default="Pending")

    items = relationship(
        "OrderItemDB",
        back_populates="order"
    ) 

class OrderItemDB(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)

    order_id = Column(Integer, ForeignKey("orders.id"))

    item_name = Column(String(100))

    quantity = Column(Integer)

    price = Column(Float)

    item_total = Column(Float)

    order = relationship(
        "OrderDB",
        back_populates="items"
    )  

class BillDB(Base):
    __tablename__ = "bills"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    order_id: Mapped[int] = mapped_column(Integer, ForeignKey("orders.id"))
    subtotal: Mapped[float] = mapped_column(Float)
    gst: Mapped[float] = mapped_column(Float)
    delivery_charge: Mapped[float] = mapped_column(Float)
    final_amount: Mapped[float] = mapped_column(Float)
    payment_status: Mapped[str] = mapped_column(String(50), default="Pending")
    payment_method: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)      