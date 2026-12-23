<template>
  <div class="space-y-6">
    <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
      <div>
        <h1 class="text-2xl font-bold text-slate-900">Purchase Orders (PO)</h1>
        <p class="text-sm text-slate-500">Create purchase orders to suppliers and receive incoming goods.</p>
      </div>
      <button @click="showModal = true" class="bg-slate-900 hover:bg-slate-800 text-white text-sm font-medium px-4 py-2.5 rounded-lg">
        + Create New PO
      </button>
    </div>

    <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse">
          <thead class="bg-slate-50 border-b border-slate-200 text-xs font-semibold text-slate-500 uppercase tracking-wider">
            <tr>
              <th class="px-5 py-3.5">PO Number</th>
              <th class="px-5 py-3.5">Supplier</th>
              <th class="px-5 py-3.5">Items</th>
              <th class="px-5 py-3.5 text-center">Status</th>
              <th class="px-5 py-3.5 text-right">Action</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100 text-sm">
            <tr v-if="orders.length === 0">
              <td colspan="5" class="px-5 py-8 text-center text-slate-400">No Purchase Orders yet.</td>
            </tr>
            <tr v-for="po in orders" :key="po.id" class="hover:bg-slate-50">
              <td class="px-5 py-3.5 font-mono text-xs font-semibold text-slate-800">{{ po.po_number }}</td>
              <td class="px-5 py-3.5 text-slate-700">{{ po.supplier_name }}</td>
              <td class="px-5 py-3.5 text-xs text-slate-600">
                <div v-for="(line, i) in po.items" :key="i">
                  • {{ line.name }} ({{ line.qty }})
                </div>
              </td>
              <td class="px-5 py-3.5 text-center">
                <span
                  class="inline-flex px-2.5 py-0.5 rounded-full text-xs font-medium border"
                  :class="po.status === 'RECEIVED'
                    ? 'bg-emerald-50 text-emerald-700 border-emerald-200'
                    : 'bg-amber-50 text-amber-700 border-amber-200'"
                >
                  {{ po.status }}
                </span>
              </td>
              <td class="px-5 py-3.5 text-right">
                <button
                  v-if="po.status === 'DRAFT'"
                  @click="receivePO(po.id)"
                  class="bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-medium px-3 py-1.5 rounded-lg"
                >
                  Receive Goods
                </button>
                <span v-else class="text-xs text-slate-400">Completed</span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showModal" class="fixed inset-0 z-50 flex items-center justify-center p-4">
      <div class="fixed inset-0 bg-slate-900/40" @click="showModal = false"></div>
      <div class="relative bg-white rounded-xl shadow-xl w-full max-w-lg p-6 z-10 max-h-[90vh] overflow-y-auto">
        <h2 class="text-lg font-semibold text-slate-900 mb-4">Create Purchase Order</h2>
        <form @submit.prevent="createPO" class="space-y-4">
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <div>
              <label class="block text-xs font-medium text-slate-700 mb-1">PO Number</label>
              <input v-model="form.po_number" required placeholder="PO-2026-001" class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
            </div>
            <div>
              <label class="block text-xs font-medium text-slate-700 mb-1">Supplier</label>
              <select v-model="form.supplier_id" required class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm bg-white">
                <option value="" disabled>Select supplier</option>
                <option v-for="s in suppliers" :key="s.id" :value="s.id">{{ s.name }}</option>
              </select>
            </div>
          </div>

          <div class="border-t pt-3 space-y-2">
            <div class="flex items-center justify-between">
              <label class="text-xs font-semibold text-slate-700">Item List</label>
              <button type="button" @click="addLine" class="text-xs text-indigo-600 font-medium hover:underline">
                + Add Line
              </button>
            </div>
            <div v-for="(line, idx) in form.items" :key="idx" class="flex gap-2 items-center">
              <select v-model="line.item_id" required class="flex-1 border border-slate-300 rounded-lg px-3 py-2 text-sm bg-white">
                <option value="" disabled>Select item</option>
                <option v-for="item in items" :key="item.id" :value="item.id">{{ item.sku }} - {{ item.name }}</option>
              </select>
              <input v-model.number="line.qty" type="number" min="1" required class="w-20 border border-slate-300 rounded-lg px-3 py-2 text-sm" />
              <button v-if="form.items.length > 1" type="button" @click="form.items.splice(idx, 1)" class="text-rose-500 text-xs px-2">Remove</button>
            </div>
          </div>

          <div class="flex justify-end gap-2 pt-3">
            <button type="button" @click="showModal = false" class="px-4 py-2 text-sm text-slate-600 hover:bg-slate-100 rounded-lg">Cancel</button>
            <button type="submit" :disabled="submitting" class="px-4 py-2 text-sm font-medium bg-indigo-600 text-white rounded-lg hover:bg-indigo-700">
              {{ submitting ? 'Saving...' : 'Save PO' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { PurchaseOrder, Supplier, Item } from '~/types'
import { usePoService } from '~/services/poService'
import { useSupplierService } from '~/services/supplierService'
import { useItemService } from '~/services/itemService'

definePageMeta({
  path: "/purchase-orders"
})

const poService = usePoService()
const supplierService = useSupplierService()
const itemService = useItemService()
const { showToast } = useToast()

const orders = ref<PurchaseOrder[]>([])
const suppliers = ref<Supplier[]>([])
const items = ref<Item[]>([])
const showModal = ref(false)
const submitting = ref(false)

const form = reactive({
  po_number: '',
  supplier_id: '' as number | string,
  items: [{ item_id: '' as number | string, qty: 1 }]
})

const loadAll = async () => {
  const [poRes, supRes, itemRes] = await Promise.all([
    poService.getAll(),
    supplierService.getAll(),
    itemService.getAll(),
  ])
  orders.value = poRes
  suppliers.value = supRes
  items.value = itemRes
}

onMounted(loadAll)

const addLine = () => form.items.push({ item_id: '', qty: 1 })

const createPO = async () => {
  submitting.value = true
  try {
    await poService.create(form)
    form.po_number = ''
    form.supplier_id = ''
    form.items = [{ item_id: '', qty: 1 }]
    showModal.value = false
    showToast('Purchase Order created successfully!')
    await loadAll()
  } catch (err: any) {
    showToast(err.data?.detail || 'Failed to create PO', 'error')
  } finally {
    submitting.value = false
  }
}

const receivePO = async (poId: number) => {
  try {
    await poService.receive(poId)
    showToast('Goods received! Stock updated automatically.')
    await loadAll()
  } catch (err: any) {
    showToast(err.data?.detail || 'Failed to receive goods', 'error')
  }
}
</script>