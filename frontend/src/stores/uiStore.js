import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useUiStore = defineStore('ui', () => {
  // --- STATE ---
  const isModalOpen = ref(false)
  const activeTab = ref('all')
  const notifications = ref([])

  // --- ACTIONS ---
  function toggleModal() {
    isModalOpen.value = !isModalOpen.value
  }

  function addNotification(message) {
    const id = Date.now()
    notifications.value.push({ id, message })
    
    setTimeout(() => {
      notifications.value = notifications.value.filter(n => n.id !== id)
    }, 3000)
  }

  return { isModalOpen, activeTab, notifications, toggleModal, addNotification }
})