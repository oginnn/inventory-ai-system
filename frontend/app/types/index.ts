export interface User {
  id: number
  username: string
  full_name: string
  role: string
}

export interface TokenResponse {
  access_token: string
  token_type: string
  user: User
}

export interface Supplier {
  id: number
  code: string
  name: string
  phone?: string | null
}

export interface Item {
  id: number
  sku: string
  name: string
  unit: string
  current_stock: number
}

export interface PurchaseOrderItem {
  sku: string
  name: string
  qty: number
}

export interface PurchaseOrder {
  id: number
  po_number: string
  supplier_name: string
  status: 'DRAFT' | 'RECEIVED'
  created_at: string
  items: PurchaseOrderItem[]
}

export interface AIResponse {
  question: string
  answer: string
}