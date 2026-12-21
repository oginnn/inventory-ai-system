from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    full_name = Column(String(100), nullable=True)
    hashed_password = Column(String(255), nullable=True)
    role = Column(String(20), default="staff")
                  
class Supplier(Base):
    __tablename__ = 'suppliers'
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(20), unique=True, index=True, nullable=False)
    name = Column(String(100), nullable=False)
    phone = Column(String(20))

class Item(Base):
    __tablename__ = 'items'
    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String(30), unique=True, index=True, nullable=False)
    name = Column(String(100), nullable=False)
    unit = Column(String(20), default='Pcs')
    current_stock = Column(Integer, default=0)

class PurchaseOrder(Base):
    __tablename__ = 'purchase_orders'
    id = Column(Integer, primary_key=True, index=True)
    po_number = Column(String(30), unique=True, index=True, nullable=False)
    supplier_id = Column(Integer, ForeignKey('suppliers.id', ondelete='RESTRICT'), nullable=False)
    status = Column(String(20), default='DRAFT')
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    supplier = relationship('Supplier')
    items = relationship('PurchaseOrderItem', back_populates='po')

class PurchaseOrderItem(Base):
    __tablename__ = 'purchase_order_items'
    id = Column(Integer, primary_key=True, index=True)
    po_id = Column(Integer, ForeignKey('purchase_orders.id', ondelete='CASCADE'))
    item_id = Column(Integer, ForeignKey('items.id', ondelete='RESTRICT'))
    qty = Column(Integer, nullable=False)

    po = relationship('PurchaseOrder', back_populates='items')
    item = relationship('Item')