<template>
  <div class="space-y-6">
    <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
      <div>
        <h1 class="text-2xl font-bold text-slate-900">Master Supplier</h1>
        <p class="text-sm text-slate-500">Kelola data pemasok barang untuk transaksi Purchase Order.</p>
      </div>
      <button @click="showModal = true" class="bg-slate-900 hover:bg-slate-800 text-white text-sm font-medium px-4 py-2.5 rounded-lg">
        + Tambah Supplier
      </button>
    </div>

    <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
      <div class="p-4 border-b border-slate-200">
        <input v-model="search" type="text" placeholder="Cari kode atau nama supplier..."
          class="w-full sm:w-72 border border-slate-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-indigo-500 focus:outline-none" />
      </div>

      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse">
          <thead class="bg-slate-50 border-b border-slate-200 text-xs font-semibold text-slate-500 uppercase tracking-wider">
            <tr>
              <th class="px-5 py-3.5">Kode</th>
              <th class="px-5 py-3.5">Nama Supplier</th>
              <th class="px-5 py-3.5">No. Telepon</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100 text-sm">
            <tr v-if="filteredSuppliers.length === 0">
              <td colspan="3" class="px-5 py-8 text-center text-slate-400">Belum ada data supplier.</td>
            </tr>
            <tr v-for="sup in filteredSuppliers" :key="sup.id" class="hover:bg-slate-50">
              <td class="px-5 py-3.5 font-mono text-xs font-medium text-slate-700">{{ sup.code }}</td>
              <td class="px-5 py-3.5 font-medium text-slate-900">{{ sup.name }}</td>
              <td class="px-5 py-3.5 text-slate-600">{{ sup.phone || '-' }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showModal" class="fixed inset-0 z-50 flex items-center justify-center p-4">
      <div class="fixed inset-0 bg-slate-900/40" @click="showModal = false"></div>
      <div class="relative bg-white rounded-xl shadow-xl w-full max-w-md p-6 z-10">
        <h2 class="text-lg font-semibold text-slate-900 mb-4">Tambah Supplier Baru</h2>
        <form @submit.prevent="addSupplier" class="space-y-4">
          <div>
            <label class="block text-xs font-medium text-slate-700 mb-1">Kode Supplier</label>
            <input v-model="form.code" required placeholder="SUPP-02" class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
          </div>
          <div>
            <label class="block text-xs font-medium text-slate-700 mb-1">Nama Supplier</label>
            <input v-model="form.name" required placeholder="PT Maju Jaya" class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
          </div>
          <div>
            <label class="block text-xs font-medium text-slate-700 mb-1">Telepon</label>
            <input v-model="form.phone" placeholder="0812xxxxxxxx" class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
          </div>
          <div class="flex justify-end gap-2 pt-2">
            <button type="button" @click="showModal = false" class="px-4 py-2 text-sm text-slate-600 hover:bg-slate-100 rounded-lg">Batal</button>
            <button type="submit" :disabled="submitting" class="px-4 py-2 text-sm font-medium bg-indigo-600 text-white rounded-lg hover:bg-indigo-700">
              {{ submitting ? 'Menyimpan...' : 'Simpan' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Supplier } from '~/types'
import { useSupplierService } from '~/services/supplierService'

const supplierService = useSupplierService()
const { showToast } = useToast()

const suppliers = ref<Supplier[]>([])
const search = ref('')
const showModal = ref(false)
const submitting = ref(false)
const form = reactive({ code: '', name: '', phone: '' })

const loadSuppliers = async () => {
  suppliers.value = await supplierService.getAll()
}

onMounted(loadSuppliers)

const filteredSuppliers = computed(() =>
  suppliers.value.filter(s =>
    s.code.toLowerCase().includes(search.value.toLowerCase()) ||
    s.name.toLowerCase().includes(search.value.toLowerCase())
  )
)

const addSupplier = async () => {
  submitting.value = true
  try {
    await supplierService.create(form)
    form.code = ''; form.name = ''; form.phone = ''
    showModal.value = false
    showToast('Supplier berhasil ditambahkan!')
    await loadSuppliers()
  } catch (err: any) {
    showToast(err.data?.detail || 'Gagal menambah supplier', 'error')
  } finally {
    submitting.value = false
  }
}
</script>