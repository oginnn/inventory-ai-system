import type { AIResponse } from '~/types'

export const useAiService = () => {
  const { apiFetch } = useApi()

  const ask = (question: string) =>
    apiFetch<AIResponse>('/ai/ask', {
      method: 'POST',
      body: { question }
    })

  return { ask }
}