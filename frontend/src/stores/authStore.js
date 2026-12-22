import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import apiClient from '@/api/client'

export const useAuthStore = defineStore('auth', () => {
  // --- STATE ---
  const user = ref(null)
  const accessToken = ref(null)

  // Track if we are currently checking the cookie on app load
  const isAuthChecking = ref(true)

  // --- GETTERS ---
  const isAuthenticated = computed(() => !!accessToken.value)

  // --- ACTIONS ---
  function setToken(token) {
    accessToken.value = token
    isAuthChecking.value = false
  }

  function logout() {
    user.value = null
    accessToken.value = null
    isAuthChecking.value = false
  }

  async function checkAuth() {
    try {
      const response = await apiClient.post('auth/refresh/')
      setToken(response.data.access_token)
    } catch (error) {
      // No cookie or expired, just clear the token
      accessToken.value = null
    } finally {
      // Always stop the loading state, whether it succeeded or failed
      isAuthChecking.value = false
    }
  }

  return { user, accessToken, isAuthenticated, isAuthChecking, setToken, logout, checkAuth }
})