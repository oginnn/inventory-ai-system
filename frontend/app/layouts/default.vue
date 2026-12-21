<template>
  <div class="min-h-screen bg-slate-50 flex text-slate-800">
    <!-- Sidebar -->
    <aside class="w-64 bg-slate-900 text-slate-300 flex flex-col shrink-0 hidden md:flex">
      <div class="h-16 flex items-center px-6 border-b border-slate-800 gap-3">
        <div class="w-8 h-8 rounded-lg bg-indigo-600 flex items-center justify-center text-white font-bold text-sm">
          ERP
        </div>
        <div>
          <h1 class="text-white font-semibold text-sm leading-tight">InvenAI</h1>
          <p class="text-[11px] text-slate-400">Procurement Suite</p>
        </div>
      </div>

      <nav class="flex-1 px-3 py-4 space-y-1">
        <NuxtLink
          to="/"
          class="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium hover:bg-slate-800 hover:text-white transition"
          active-class="bg-indigo-600 text-white"
        >
          <span>Dashboard</span>
        </NuxtLink>
        <NuxtLink
          to="/items"
          class="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium hover:bg-slate-800 hover:text-white transition"
          active-class="bg-indigo-600 text-white"
        >
          <span>Items</span>
        </NuxtLink>
        <NuxtLink
          to="/suppliers"
          class="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium hover:bg-slate-800 hover:text-white transition"
          active-class="bg-indigo-600 text-white"
        >
          <span>Suppliers</span>
        </NuxtLink>
        <NuxtLink
          to="/purchase-orders"
          class="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium hover:bg-slate-800 hover:text-white transition"
          active-class="bg-indigo-600 text-white"
        >
          <span>Purchase Orders</span>
        </NuxtLink>
      </nav>

      <div class="p-4 border-t border-slate-800 text-xs text-slate-400 flex items-center justify-between">
        <div>
          <p class="text-slate-200 font-medium">{{ user?.full_name || 'User' }}</p>
          <p class="capitalize">{{ user?.role || 'staff' }}</p>
        </div>
        <button @click="logout" class="text-rose-400 hover:text-rose-300 font-medium">
          Keluar
        </button>
      </div>
    </aside>

    <!-- Main Area -->
    <div class="flex-1 flex flex-col min-w-0">
      <!-- Topbar -->
      <header class="h-16 bg-white border-b border-slate-200 px-6 flex items-center justify-between sticky top-0 z-20">
        <div class="flex items-center gap-2 text-sm text-slate-500">
          <span class="w-2 h-2 rounded-full bg-emerald-500"></span>
          <span>FastAPI + Gemini 3.5 Connected</span>
        </div>

        <button
          @click="isAiOpen = true"
          class="inline-flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium px-4 py-2 rounded-lg shadow-sm transition"
        >
          <span>Ask AI Copilot</span>
        </button>
      </header>

      <!-- Page Content -->
      <main class="flex-1 p-6 max-w-7xl w-full mx-auto">
        <slot />
      </main>
    </div>

    <!-- Global Toast -->
    <ToastNotification />

    <!-- AI Slide-Over Drawer -->
    <div v-if="isAiOpen" class="fixed inset-0 z-50 flex justify-end">
      <div class="fixed inset-0 bg-slate-900/40 backdrop-blur-[1px]" @click="isAiOpen = false"></div>
      <div class="relative w-full max-w-md bg-white h-full shadow-2xl flex flex-col z-10">
        <div class="px-5 py-4 border-b border-slate-200 flex items-center justify-between bg-slate-50">
          <div>
            <h2 class="font-semibold text-slate-800">AI Inventory Copilot</h2>
            <p class="text-xs text-slate-500">Terhubung langsung ke PostgreSQL</p>
          </div>
          <button
            @click="isAiOpen = false"
            class="text-slate-400 hover:text-slate-700 px-2 py-1 rounded text-sm font-medium"
          >
            Tutup
          </button>
        </div>
        <div class="flex-1 overflow-hidden p-4 flex flex-col">
          <AiAssistant />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
const { user, logout } = useApi()
const isAiOpen = ref(false)
</script>