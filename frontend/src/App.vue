<template>
  <!-- Global Loading Screen -->
  <div v-if="authStore.isAuthChecking" class="d-flex align-items-center justify-content-center min-vh-100 bg-light">
    <div class="text-center">
      <div class="spinner-border text-primary mb-3" style="width: 3rem; height: 3rem;" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
      <h4 class="text-muted fw-bold">Securing your vault...</h4>
    </div>
  </div>

  <!-- Main App Content -->
  <template v-else>
    <router-view />

    <!-- Toast Container -->
    <div class="toast-container position-fixed bottom-0 end-0 p-3" style="z-index: 1055">
      <div 
        v-for="note in uiStore.notifications" 
        :key="note.id"
        class="toast show align-items-center text-white border-0 shadow"
        :class="note.type === 'danger' ? 'bg-danger' : 'bg-success'"
        role="alert"
      >
        <div class="d-flex">
          <div class="toast-body fw-bold">
            {{ note.message }}
          </div>
        </div>
      </div>
    </div>
  </template>
</template>

<script setup>
import { onMounted } from 'vue'
import { useUiStore, useAuthStore } from '@/stores'

const uiStore = useUiStore()
const authStore = useAuthStore()

onMounted(async () => {
  await authStore.checkAuth()
})
</script>