<template>
  <router-view />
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

<script setup>
import { RouterView } from 'vue-router'
import { useAuthStore, useVaultStore, useUiStore } from './stores'

const auth = useAuthStore()
const vault = useVaultStore()
const uiStore = useUiStore() = useUiStore()
console.log("Stores loaded!", auth.isAuthenticated, vault.passwords.length, ui.isModalOpen)
</script>

<style>

body {
  margin: 0;
  font-family: sans-serif;
}

</style>