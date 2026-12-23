<template>
  <div class="space-y-6">
    <div>
      <h1 class="text-2xl font-bold text-slate-900">Dashboard Overview</h1>
      <p class="text-sm text-slate-500">Summary of inventory, suppliers, and Purchase Orders.</p>
    </div>

    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <div class="bg-white p-5 rounded-xl border border-slate-200 shadow-sm">
        <p class="text-xs font-medium text-slate-500 uppercase tracking-wider">Total Items (SKU)</p>
        <p class="text-2xl font-bold text-slate-900 mt-1">{{ items.length }}</p>
      </div>
      <div class="bg-white p-5 rounded-xl border border-slate-200 shadow-sm">
        <p class="text-xs font-medium text-slate-500 uppercase tracking-wider">Total Suppliers</p>
        <p class="text-2xl font-bold text-indigo-600 mt-1">{{ suppliers.length }}</p>
      </div>
      <div class="bg-white p-5 rounded-xl border border-slate-200 shadow-sm">
        <p class="text-xs font-medium text-slate-500 uppercase tracking-wider">Total Purchase Orders</p>
        <p class="text-2xl font-bold text-emerald-600 mt-1">{{ orders.length }}</p>
      </div>
      <div class="bg-white p-5 rounded-xl border border-slate-200 shadow-sm">
        <p class="text-xs font-medium text-slate-500 uppercase tracking-wider">Low Stock (≤ 10)</p>
        <p class="text-2xl font-bold text-amber-600 mt-1">{{ lowStockCount }}</p>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
        <div class="px-5 py-4 border-b border-slate-200 flex items-center justify-between">
          <h2 class="font-semibold text-slate-800 text-sm">Items</h2>
          <NuxtLink to="/items" class="text-xs font-medium text-indigo-600 hover:underline">View all →</NuxtLink>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-left text-sm">
            <thead class="bg-slate-50 text-xs text-slate-500 uppercase">
              <tr>
                <th class="px-5 py-2.5">SKU</th>
                <th class="px-5 py-2.5">Name</th>
                <th class="px-5 py-2.5 text-right">Stock</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              <tr v-if="items.length === 0">
                <td colspan="3" class="px-5 py-6 text-center text-slate-400 text-xs">No items available yet.</td>
              </tr>
              <tr v-for="item in items.slice(0, 5)" :key="item.id">
                <td class="px-5 py-2.5 font-mono text-xs text-slate-600">{{ item.sku }}</td>
                <td class="px-5 py-2.5 font-medium text-slate-800">{{ item.name }}</td>
                <td class="px-5 py-2.5 text-right font-semibold text-slate-900">{{ item.current_stock }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
        <div class="px-5 py-4 border-b border-slate-200 flex items-center justify-between">
          <h2 class="font-semibold text-slate-800 text-sm">Suppliers</h2>
          <NuxtLink to="/suppliers" class="text-xs font-medium text-indigo-600 hover:underline">View all →</NuxtLink>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-left text-sm">
            <thead class="bg-slate-50 text-xs text-slate-500 uppercase">
              <tr>
                <th class="px-5 py-2.5">Code</th>
                <th class="px-5 py-2.5">Supplier Name</th>
                <th class="px-5 py-2.5">Phone</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              <tr v-if="suppliers.length === 0">
                <td colspan="3" class="px-5 py-6 text-center text-slate-400 text-xs">No suppliers available yet.</td>
              </tr>
              <tr v-for="sup in suppliers.slice(0, 5)" :key="sup.id">
                <td class="px-5 py-2.5 font-mono text-xs text-slate-600">{{ sup.code }}</td>
                <td class="px-5 py-2.5 font-medium text-slate-800">{{ sup.name }}</td>
                <td class="px-5 py-2.5 text-slate-500 text-xs">{{ sup.phone || '-' }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
      <div class="px-5 py-4 border-b border-slate-200 flex items-center justify-between">
        <h2 class="font-semibold text-slate-800 text-sm">Recent Purchase Orders</h2>
        <NuxtLink to="/purchase-orders" class="text-xs font-medium text-indigo-600 hover:underline">View all →</NuxtLink>
      </div>
      <div class="overflow-x-auto">
        <table class="w-full text-left text-sm">
          <thead class="bg-slate-50 text-xs text-slate-500 uppercase">
            <tr>
              <th class="px-5 py-2.5">PO Number</th>
              <th class="px-5 py-2.5">Supplier</th>
              <th class="px-5 py-2.5">Line Items</th>
              <th class="px-5 py-2.5 text-center">Status</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr v-if="orders.length === 0">
              <td colspan="4" class="px-5 py-6 text-center text-slate-400 text-xs">No Purchase Orders yet.</td>
            </tr>
            <tr v-for="po in orders.slice(0, 5)" :key="po.id">
              <td class="px-5 py-2.5 font-mono text-xs font-medium text-slate-800">{{ po.po_number }}</td>
              <td class="px-5 py-2.5 text-slate-700">{{ po.supplier_name }}</td>
              <td class="px-5 py-2.5 text-slate-500">{{ po.items?.length || 0 }} item(s)</td>
              <td class="px-5 py-2.5 text-center">
                <span
                  class="inline-flex px-2.5 py-0.5 rounded-full text-xs font-medium border"
                  :class="po.status === 'RECEIVED'
                    ? 'bg-emerald-50 text-emerald-700 border-emerald-200'
                    : 'bg-amber-50 text-amber-700 border-amber-200'"
                >
                  {{ po.status }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Item, Supplier, PurchaseOrder } from '~/types'
import { useItemService } from '~/services/itemService'
import { useSupplierService } from '~/services/supplierService'
import { usePoService } from '~/services/poService'

const itemService = useItemService()
const supplierService = useSupplierService()
const poService = usePoService()

const items = ref<Item[]>([])
const suppliers = ref<Supplier[]>([])
const orders = ref<PurchaseOrder[]>([])

const lowStockCount = computed(() =>
  items.value.filter((i: Item) => i.current_stock <= 10).length
)

onMounted(async () => {
  const [itemRes, supRes, poRes] = await Promise.all([
    itemService.getAll(),
    supplierService.getAll(),
    poService.getAll(),
  ])
  items.value = itemRes
  suppliers.value = supRes
  orders.value = poRes
})
</script>