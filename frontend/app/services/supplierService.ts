import type { Supplier } from '~/types'

export const useSupplierService = () => {
  const { apiFetch } = useApi()

  const getAll = () => apiFetch<Supplier[]>('/suppliers')

  const create = (payload: { code: string; name: string; phone?: string }) =>
    apiFetch<Supplier>('/suppliers', { method: 'POST', body: payload })

  return { getAll, create }
}