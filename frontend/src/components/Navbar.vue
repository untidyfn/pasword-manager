<template>
  <nav class="navbar navbar-dark bg-dark shadow-sm mb-4">
    <div class="container">
      <span class="navbar-brand fw-bold">
        <i class="bi bi-shield-lock-fill me-2"></i> Password Manager
      </span>
      
      <button 
        @click="handleLogout" 
        class="btn btn-outline-light btn-sm fw-bold border-2" 
        :disabled="isLoggingOut"
      >
        <span v-if="isLoggingOut" class="spinner-border spinner-border-sm me-2" role="status"></span>
        {{ isLoggingOut ? 'Logging out...' : 'Logout' }}
      </button>
    </div>
  </nav>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore, useUiStore } from '@/stores'
import apiClient from '@/api/client'

const router = useRouter()
const authStore = useAuthStore()
const uiStore = useUiStore()
const isLoggingOut = ref(false)

const handleLogout = async () => {
  isLoggingOut.value = true
  
  try {
    await apiClient.post('auth/logout/')
  } catch (error) {
    console.warn('Backend logout failed, clearing local state anyway.', error)
  } finally {
    authStore.logout()
    
    uiStore.addNotification('Logged out successfully.', 'success')
    
    router.push('/login')
    
    isLoggingOut.value = false
  }
}
</script>