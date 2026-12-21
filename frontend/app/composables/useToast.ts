interface ToastState {
  show: boolean
  message: string
  type: 'success' | 'error'
}

export const useToast = () => {
  const toast = useState<ToastState>('app_toast', () => ({
    show: false,
    message: '',
    type: 'success',
  }))

  let timer: ReturnType<typeof setTimeout> | null = null

  const showToast = (message: string, type: 'success' | 'error' = 'success') => {
    toast.value = { show: true, message, type }
    if (timer) clearTimeout(timer)
    timer = setTimeout(() => {
      toast.value.show = false
    }, 3000)
  }

  return { toast, showToast }
}