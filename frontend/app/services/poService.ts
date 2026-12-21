import type { PurchaseOrder } from '~/types'

export const usePoService = () => {
  const { apiFetch } = useApi()

  const getAll = () => apiFetch<PurchaseOrder[]>('/purchase-orders')

  const create = (payload: {
    po_number: string
    supplier_id: number | string
    items: { item_id: number | string; qty: number }[]
  }) => apiFetch('/purchase-orders', { method: 'POST', body: payload })

  const receive = (poId: number) =>
    apiFetch(`/purchase-orders/${poId}/receive`, { method: 'POST' })

  return { getAll, create, receive }
}