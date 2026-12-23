import os
from google import genai
from google.genai import types
from sqlalchemy.orm import Session
from . import models

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ask_inventory_ai(question: str, db: Session) -> str:
    # Tools automatically called by Gemini to read live database records
    def get_all_items_stock() -> list[dict]:
        """Retrieve all items along with their current stock quantity."""
        items = db.query(models.Item).all()
        return [
            {
                "sku": i.sku,
                "name": i.name,
                "stock": i.current_stock,
                "unit": i.unit,
            }
            for i in items
        ]

    def get_low_stock_items(threshold: int = 10) -> list[dict]:
        """Find items whose stock is less than or equal to the given threshold."""
        items = (
            db.query(models.Item)
            .filter(models.Item.current_stock <= threshold)
            .all()
        )
        return [
            {
                "sku": i.sku,
                "name": i.name,
                "stock": i.current_stock,
                "unit": i.unit,
            }
            for i in items
        ]

    def get_suppliers() -> list[dict]:
        """Retrieve all registered suppliers."""
        suppliers = db.query(models.Supplier).all()
        return [
            {
                "code": s.code,
                "name": s.name,
                "phone": s.phone,
            }
            for s in suppliers
        ]

    def get_purchase_orders() -> list[dict]:
        """Retrieve all purchase orders along with their status and supplier."""
        pos = db.query(models.PurchaseOrder).all()
        return [
            {
                "po_number": po.po_number,
                "supplier": po.supplier.name if po.supplier else "-",
                "status": po.status,
            }
            for po in pos
        ]

    system_instruction = (
        "You are an AI Assistant for the company's Inventory & Procurement System. "
        "Always use the available tools to fetch real data from the database before answering. "
        "Reply concisely, professionally, and in a structured format in English (or match the user's language if asked in Indonesian). "
        "Never fabricate stock levels, suppliers, or purchase order data."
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
                get_purchase_orders,
            ],
            temperature=0.2,
        ),
    )

    return response.text