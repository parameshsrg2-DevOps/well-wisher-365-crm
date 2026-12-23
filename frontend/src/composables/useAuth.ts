import { ref, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'

export function useAuth() {
  const authStore = useAuthStore()

  const user = computed(() => authStore.user)
  const isAuthenticated = computed(() => !!authStore.token)

  const login = async (email: string, password: string) => {
    return authStore.login(email, password)
  }

  const logout = () => {
    authStore.logout()
  }

  const register = async (data: any) => {
    return authStore.register(data)
  }

  return {
    user,
    isAuthenticated,
    login,
    logout,
    register,
  }
}