import type { Item } from '~/types'

export const useItemService = () => {
  const { apiFetch } = useApi()

  const getAll = () => apiFetch<Item[]>('/items')

  const create = (payload: { sku: string; name: string; unit: string }) =>
    apiFetch<Item>('/items', { method: 'POST', body: payload })

  return { getAll, create }
}