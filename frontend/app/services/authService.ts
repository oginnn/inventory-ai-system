import type { TokenResponse, User } from '~/types'

export const useAuthService = () => {
  const { apiFetch } = useApi()

  const login = (payload: { username: string; password: string }) =>
    apiFetch<TokenResponse>('/auth/login', { method: 'POST', body: payload })

  const register = (payload: { username: string; full_name: string; password: string }) =>
    apiFetch<User>('/auth/register', { method: 'POST', body: payload })

  return { login, register }
}