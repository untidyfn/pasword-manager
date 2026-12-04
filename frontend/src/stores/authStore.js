import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  // --- STATE ---
  const user = ref(null)
  const accessToken = ref(null)

  // --- GETTERS ---
  const isAuthenticated = computed(() => !!accessToken.value)

  // --- ACTIONS ---
  function setToken(token) {
    accessToken.value = token
  }

  function logout() {
    user.value = null
    accessToken.value = null
  }

  return { user, accessToken, isAuthenticated, setToken, logout }
})