import os
from google import genai
from google.genai import types
from sqlalchemy.orm import Session
from . import models

client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def ask_inventory_ai(question: str, db: Session) -> str:
    # tools yang bisa dipanggil otomatis oleh gemini untuk membaca database
    def get_all_items_stock() -> list[dict]:
        # mengambil semua daftar item + qty dari database
        items = db.query(models.Item).all()
        return [
            {
                "sku": i.sku,
                "nama": i.name,
                "stok": i.current_stock,
                "satuan": i.unit
            }
            for i in items
        ]

    def get_low_stock_items(threshold: int = 10) -> list[dict]:
        # mencari item yang stoknya kurang atau sama dengan batas tertentu(threshold)
        items = db.query(models.Item).filter(models.Item.current_stock <= threshold).all()
        return [
            {
                "sku": i.sku,
                "nama": i.name,
                "stok": i.current_stock,
                "satuan": i.unit
            }
            for i in items
        ]

    def get_suppliers() -> list[dict]:
        # mengambil semua supplier yang terdaftar
        suppliers = db.query(models.Supplier).all()
        return [
            {
                "kode": s.code,
                "nama": s.name,
                "telepon": s.phone
            }
            for s in suppliers
        ]

    def get_purchase_orders() -> list[dict]:
        # mengambil daftar PO beserta statusnya
        pos = db.query(models.PurchaseOrder).all()
        return [
            {
                "po_number": po.po_number,
                "supplier": po.supplier.name if po.supplier else "-",
                "status": po.status
            }
            for po in pos
        ]

    system_instruction = (
        "Anda adalah AI Assistant untuk Sistem Inventory & Procurement perusahaan. "
        "Gunakan tools yang tersedia untuk mengambil data asli dari database sebelum menjawab. "
        "Jawablah dalam bahasa Indonesia yang ringkas, profesional, dan terstruktur. "
        "Jangan pernah mengarang data stok atau supplier."
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            tools=[
                get_all_items_stock,
                get_low_stock_items,
                get_suppliers,
                get_purchase_orders
            ],
            temperature=0.2
        )
    )

    return response.text