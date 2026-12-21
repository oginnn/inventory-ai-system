<template>
  <div class="flex flex-col h-full">
    <div ref="chatBox" class="flex-1 overflow-y-auto space-y-3 pr-1 mb-3">
      <div v-if="messages.length === 0" class="py-6 text-center space-y-4">
        <p class="text-sm text-slate-500">
          Tanyakan kondisi stok, supplier, atau Purchase Order secara langsung:
        </p>
        <div class="flex flex-wrap gap-2 justify-center">
          <button
            v-for="prompt in quickPrompts"
            :key="prompt"
            @click="usePrompt(prompt)"
            class="text-xs bg-slate-100 hover:bg-indigo-50 hover:text-indigo-700 text-slate-600 border border-slate-200 px-3 py-1.5 rounded-full transition"
          >
            {{ prompt }}
          </button>
        </div>
      </div>

      <div
        v-for="(msg, idx) in messages"
        :key="idx"
        :class="msg.role === 'user' ? 'text-right' : 'text-left'"
      >
        <div
          v-if="msg.role === 'user'"
          class="inline-block max-w-[85%] rounded-2xl rounded-tr-sm px-4 py-2 text-sm bg-indigo-600 text-white"
        >
          {{ msg.text }}
        </div>
        <div
          v-else
          class="ai-markdown inline-block max-w-[90%] rounded-2xl rounded-tl-sm px-4 py-2.5 text-sm bg-slate-100 text-slate-800 text-left border border-slate-200"
          v-html="renderMarkdown(msg.text)"
        />
      </div>

      <div v-if="loading" class="text-left">
        <span class="inline-block bg-slate-100 text-slate-500 text-xs px-3 py-1.5 rounded-full animate-pulse border border-slate-200">
          Membaca database & menyusun jawaban...
        </span>
      </div>
    </div>

    <form @submit.prevent="sendQuestion" class="flex gap-2 pt-3 border-t border-slate-200">
      <input
        v-model="input"
        type="text"
        placeholder="Tanya soal stok, supplier, atau PO..."
        class="flex-1 border border-slate-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500"
        :disabled="loading"
      />
      <button
        type="submit"
        class="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-lg text-sm font-medium disabled:opacity-50 transition"
        :disabled="loading || !input.trim()"
      >
        Kirim
      </button>
    </form>
  </div>
</template>

<script setup lang="ts">
import { marked } from 'marked'
import DOMPurify from 'dompurify'
import { useAiService } from '~/services/aiService'

const aiService = useAiService()
const input = ref('')
const loading = ref(false)
const messages = ref<{ role: 'user' | 'ai'; text: string }[]>([])
const chatBox = ref<HTMLElement | null>(null)

const quickPrompts = [
  'Daftar supplier terdaftar',
  'Barang apa saja yang stoknya di bawah 10?',
  'Ringkasan semua stok barang'
]

const renderMarkdown = (text: string) => {
  if (!text) return ''
  const rawHtml = marked.parse(text, { breaks: true }) as string
  return import.meta.client ? DOMPurify.sanitize(rawHtml) : rawHtml
}

const usePrompt = (prompt: string) => {
  input.value = prompt
  sendQuestion()
}

const sendQuestion = async () => {
  const question = input.value.trim()
  if (!question) return

  messages.value.push({ role: 'user', text: question })
  input.value = ''
  loading.value = true

  await nextTick()
  if (chatBox.value) chatBox.value.scrollTop = chatBox.value.scrollHeight

  try {
    const res = await aiService.ask(question)
    messages.value.push({ role: 'ai', text: res.answer })
  } catch {
    messages.value.push({
      role: 'ai',
      text: 'Maaf, terjadi gangguan saat menghubungi server AI.'
    })
  } finally {
    loading.value = false
    await nextTick()
    if (chatBox.value) chatBox.value.scrollTop = chatBox.value.scrollHeight
  }
}
</script>

<style scoped>
.ai-markdown :deep(ul) { list-style-type: disc; padding-left: 1.25rem; margin: 0.4rem 0; }
.ai-markdown :deep(ol) { list-style-type: decimal; padding-left: 1.25rem; margin: 0.4rem 0; }
.ai-markdown :deep(li) { margin-bottom: 0.2rem; }
.ai-markdown :deep(strong) { font-weight: 600; }
.ai-markdown :deep(p) { margin-bottom: 0.4rem; }
.ai-markdown :deep(p:last-child) { margin-bottom: 0; }
</style>