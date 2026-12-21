<template>
  <div class="space-y-6">
    <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
      <div>
        <h1 class="text-2xl font-bold text-slate-900">Master Barang (Items)</h1>
        <p class="text-sm text-slate-500">Kelola daftar SKU, satuan, dan pantau jumlah stok saat ini.</p>
      </div>
      <button
        @click="showModal = true"
        class="bg-slate-900 hover:bg-slate-800 text-white text-sm font-medium px-4 py-2.5 rounded-lg shadow-sm"
      >
        + Tambah Barang
      </button>
    </div>

    <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
      <div class="p-4 border-b border-slate-200 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Cari SKU atau nama barang..."
          class="w-full sm:w-72 border border-slate-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-indigo-500 focus:outline-none"
        />
        <label class="inline-flex items-center gap-2 text-sm text-slate-600 cursor-pointer">
          <input v-model="onlyLowStock" type="checkbox" class="rounded text-indigo-600 focus:ring-indigo-500" />
          Stok menipis saja (≤ 10)
        </label>
      </div>

      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse">
          <thead class="bg-slate-50 border-b border-slate-200 text-xs font-semibold text-slate-500 uppercase tracking-wider">
            <tr>
              <th class="px-5 py-3.5">SKU</th>
              <th class="px-5 py-3.5">Nama Barang</th>
              <th class="px-5 py-3.5">Satuan</th>
              <th class="px-5 py-3.5 text-right">Stok Saat Ini</th>
              <th class="px-5 py-3.5 text-center">Status</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100 text-sm">
            <tr v-if="loading">
              <td colspan="5" class="px-5 py-8 text-center text-slate-400">Memuat data barang...</td>
            </tr>
            <tr v-else-if="filteredItems.length === 0">
              <td colspan="5" class="px-5 py-8 text-center text-slate-400">Belum ada barang yang sesuai.</td>
            </tr>
            <tr v-for="item in filteredItems" :key="item.id" class="hover:bg-slate-50">
              <td class="px-5 py-3.5 font-mono text-xs font-medium text-slate-700">{{ item.sku }}</td>
              <td class="px-5 py-3.5 font-medium text-slate-900">{{ item.name }}</td>
              <td class="px-5 py-3.5 text-slate-500">{{ item.unit }}</td>
              <td class="px-5 py-3.5 text-right font-semibold text-slate-900">{{ item.current_stock }}</td>
              <td class="px-5 py-3.5 text-center">
                <span v-if="item.current_stock === 0" class="inline-flex px-2.5 py-0.5 rounded-full text-xs font-medium bg-rose-50 text-rose-700 border border-rose-200">Habis</span>
                <span v-else-if="item.current_stock <= 10" class="inline-flex px-2.5 py-0.5 rounded-full text-xs font-medium bg-amber-50 text-amber-700 border border-amber-200">Menipis</span>
                <span v-else class="inline-flex px-2.5 py-0.5 rounded-full text-xs font-medium bg-emerald-50 text-emerald-700 border border-emerald-200">Aman</span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showModal" class="fixed inset-0 z-50 flex items-center justify-center p-4">
      <div class="fixed inset-0 bg-slate-900/40" @click="showModal = false"></div>
      <div class="relative bg-white rounded-xl shadow-xl w-full max-w-md p-6 z-10">
        <h2 class="text-lg font-semibold text-slate-900 mb-4">Tambah Barang Baru</h2>
        <form @submit.prevent="addItem" class="space-y-4">
          <div>
            <label class="block text-xs font-medium text-slate-700 mb-1">Kode SKU</label>
            <input v-model="form.sku" required placeholder="BRG-001" class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
          </div>
          <div>
            <label class="block text-xs font-medium text-slate-700 mb-1">Nama Barang</label>
            <input v-model="form.name" required placeholder="Laptop Dell Latitude" class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
          </div>
          <div>
            <label class="block text-xs font-medium text-slate-700 mb-1">Satuan</label>
            <input v-model="form.unit" required placeholder="Pcs / Box / Unit" class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
          </div>
          <div class="flex justify-end gap-2 pt-2">
            <button type="button" @click="showModal = false" class="px-4 py-2 text-sm text-slate-600 hover:bg-slate-100 rounded-lg">Batal</button>
            <button type="submit" :disabled="submitting" class="px-4 py-2 text-sm font-medium bg-indigo-600 hover:bg-indigo-700 text-white rounded-lg disabled:opacity-50">
              {{ submitting ? 'Menyimpan...' : 'Simpan Barang' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Item } from '~/types'
import { useItemService } from '~/services/itemService'

const itemService = useItemService()
const { showToast } = useToast()

const items = ref<Item[]>([])
const loading = ref(true)
const searchQuery = ref('')
const onlyLowStock = ref(false)
const showModal = ref(false)
const submitting = ref(false)
const form = reactive({ sku: '', name: '', unit: 'Pcs' })

const loadItems = async () => {
  loading.value = true
  try {
    items.value = await itemService.getAll()
  } finally {
    loading.value = false
  }
}

onMounted(loadItems)

const filteredItems = computed(() =>
  items.value.filter(item => {
    const matchSearch =
      item.sku.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      item.name.toLowerCase().includes(searchQuery.value.toLowerCase())
    const matchStock = onlyLowStock.value ? item.current_stock <= 10 : true
    return matchSearch && matchStock
  })
)

const addItem = async () => {
  submitting.value = true
  try {
    await itemService.create(form)
    form.sku = ''; form.name = ''; form.unit = 'Pcs'
    showModal.value = false
    showToast('Barang berhasil ditambahkan!')
    await loadItems()
  } catch (err: any) {
    showToast(err.data?.detail || 'Gagal menyimpan barang', 'error')
  } finally {
    submitting.value = false
  }
}
</script>