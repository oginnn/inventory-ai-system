export const useApi = () => {
  const config = useRuntimeConfig()
  const token = useCookie('auth_token', { maxAge: 60 * 60 * 12 })
  const user = useCookie<{ username: string; full_name: string; role: string } | null>('auth_user')

  const apiFetch = <T>(url: string, options: any = {}) => {
    return $fetch<T>(`${config.public.apiBase}${url}`, {
      ...options,
      headers: {
        ...(options.headers || {}),
        ...(token.value ? { Authorization: `Bearer ${token.value}` } : {}),
      },
    })
  }

  const logout = () => {
    token.value = null
    user.value = null
    navigateTo('/login')
  }

  return { token, user, apiFetch, logout }
}