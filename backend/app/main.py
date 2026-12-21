from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List

from . import models, schemas
from .database import engine, get_db
from .ai_service import ask_inventory_ai
from .auth import hash_password, verify_password, create_access_token, get_current_user

# buat tabel otomatis di database
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Inventory & Procurement API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# AUTHENTICATION (JWT)
@app.post("/api/auth/register", response_model=schemas.UserResponse)
def register(user_data: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.username == user_data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username sudah digunakan")

    new_user = models.User(
        username = user_data.username,
        full_name = user_data.full_name,
        hashed_password = hash_password(user_data.password),
        role="admin"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/api/auth/login", response_model=schemas.TokenResponse)
def login(payload: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == payload.username).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Username atau password salah")
    token = create_access_token(data={"sub": user.username})
    return {
        "access_token": token,
        "user": user
    }

# master supplier
@app.post("/api/suppliers", response_model=schemas.SupplierResponse)
def create_supplier(
    supplier: schemas.SupplierCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_supplier = models.Supplier(**supplier.model_dump())
    db.add(db_supplier)
    try:
        db.commit()
        db.refresh(db_supplier)
        return db_supplier
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Kode supplier sudah digunakan!")

@app.get("/api/suppliers", response_model=List[schemas.SupplierResponse])
def get_suppliers(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.Supplier).all()

# master item
@app.post("/api/items", response_model=schemas.ItemResponse)
def create_item(
    item: schemas.ItemCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_item = models.Item(**item.model_dump())
    db.add(db_item)
    try:
        db.commit()
        db.refresh(db_item)
        return db_item
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="SKU item sudah terdaftar!")

@app.get("/api/items", response_model=List[schemas.ItemResponse])
def get_items(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.Item).all()

# PO & STOK
@app.post("/api/purchase-orders")
def create_po(
    po_data: schemas.POCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    new_po = models.PurchaseOrder(
        po_number=po_data.po_number,
        supplier_id=po_data.supplier_id,
        status='DRAFT'
    )
    db.add(new_po)
    db.flush()

    for item in po_data.items:
        db.add(models.PurchaseOrderItem(
            po_id=new_po.id,
            item_id=item.item_id,
            qty=item.qty
        ))

    try:
        db.commit()
        return {
            "message": "PO berhasil dibuat",
            "po_id": new_po.id
        }
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Nomor PO duplikat atau data tidak valid")

@app.post("/api/purchase-orders/{po_id}/receive")
def receive_po(
    po_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    po = db.query(models.PurchaseOrder).filter(models.PurchaseOrder.id == po_id).first()
    if not po:
        raise HTTPException(status_code=404, detail="PO tidak ditemukan")

    if po.status == "RECEIVED":
        raise HTTPException(status_code=400, detail="PO ini sudah diterima sebelumnya")

    for po_item in po.items:
        item = db.query(models.Item).filter(models.Item.id == po_item.item_id).first()
        item.current_stock += po_item.qty

    po.status = "RECEIVED"
    db.commit()
    return {
        "message": f"PO {po.po_number} berhasil diterima dan stok diperbarui"
    }

@app.get("/api/purchase-orders")
def get_purchase_orders(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    pos = db.query(models.PurchaseOrder).order_by(models.PurchaseOrder.id.desc()).all()
    return [
        {
            "id": po.id,
            "po_number": po.po_number,
            "supplier_name": po.supplier.name if po.supplier else "-",
            "status": po.status,
            "created_at": po.created_at,
            "items": [
                {
                    "sku": item.item.sku if item.item else "-",
                    "name": item.item.name if item.item else "-",
                    "qty": item.qty
                }
                for item in po.items
            ]
        }
        for po in pos
    ]

# AI Assistant endpoint
@app.post("/api/ai/ask")
def ask_ai(
    payload: schemas.AIQuestionRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    try:
        answer = ask_inventory_ai(payload.question, db)
        return {
            "question": payload.question,
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Gagal memproses AI: {str(e)}")