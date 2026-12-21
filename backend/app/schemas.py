from pydantic import BaseModel
from typing import List, Optional

# AUTH / JWT
class UserCreate(BaseModel):
    username: str
    full_name: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    full_name: str
    role: str
    class Config:
        from_attributes = True

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse

# SUPPLIER
class SupplierCreate(BaseModel):
    code: str
    name: str
    phone: Optional[str] = None

class SupplierResponse(SupplierCreate):
    id: int
    class Config:
        from_attributes = True

# ITEM
class ItemCreate(BaseModel):
    sku: str
    name: str
    unit: str = 'Pcs'

class ItemResponse(ItemCreate):
    id: int
    current_stock: int
    class Config:
        from_attributes = True

# PO
class POItemCreate(BaseModel):
    item_id: int
    qty: int

class POCreate(BaseModel):
    po_number: str
    supplier_id: int
    items: List[POItemCreate]

# AI Request
class AIQuestionRequest(BaseModel):
    question: str