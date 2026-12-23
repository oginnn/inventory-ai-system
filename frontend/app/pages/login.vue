<template>
  <div class="min-h-screen bg-slate-900 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl shadow-xl w-full max-w-md p-8">
      <div class="flex items-center gap-3 mb-6">
        <div class="w-10 h-10 rounded-lg bg-indigo-600 flex items-center justify-center text-white font-bold">
          ERP
        </div>
        <div>
          <h1 class="text-xl font-bold text-slate-900">InvenAI System</h1>
          <p class="text-xs text-slate-500">Sign in to manage inventory & POs</p>
        </div>
      </div>

      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div v-if="isRegister">
          <label class="block text-xs font-medium text-slate-700 mb-1">Full Name</label>
          <input v-model="form.full_name" required class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-indigo-500 focus:outline-none" />
        </div>
        <div>
          <label class="block text-xs font-medium text-slate-700 mb-1">Username</label>
          <input v-model="form.username" required class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-indigo-500 focus:outline-none" />
        </div>
        <div>
          <label class="block text-xs font-medium text-slate-700 mb-1">Password</label>
          <input v-model="form.password" type="password" required class="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-indigo-500 focus:outline-none" />
        </div>

        <p v-if="errorMsg" class="text-xs text-rose-600 bg-rose-50 border border-rose-200 rounded-lg p-2.5">
          {{ errorMsg }}
        </p>

        <button
          type="submit"
          :disabled="loading"
          class="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-medium py-2.5 rounded-lg text-sm transition disabled:opacity-50"
        >
          {{ loading ? 'Processing...' : isRegister ? 'Register Account' : 'Sign In' }}
        </button>
      </form>

      <p class="text-center text-xs text-slate-500 mt-5">
        {{ isRegister ? 'Already have an account?' : "Don't have an account?" }}
        <button @click="isRegister = !isRegister; errorMsg = ''" class="text-indigo-600 font-semibold hover:underline">
          {{ isRegister ? 'Sign in here' : 'Register now' }}
        </button>
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useAuthService } from '~/services/authService'

definePageMeta({ layout: false })

const { token, user } = useApi()
const authService = useAuthService()

const isRegister = ref(false)
const loading = ref(false)
const errorMsg = ref('')
const form = reactive({ username: '', full_name: '', password: '' })

const handleSubmit = async () => {
  loading.value = true
  errorMsg.value = ''
  try {
    if (isRegister.value) {
      await authService.register(form)
      isRegister.value = false
    }
    const res = await authService.login({
      username: form.username,
      password: form.password
    })
    token.value = res.access_token
    user.value = res.user
    navigateTo('/')
  } catch (err: any) {
    errorMsg.value = err.data?.detail || 'An authentication error occurred'
  } finally {
    loading.value = false
  }
}
</script>