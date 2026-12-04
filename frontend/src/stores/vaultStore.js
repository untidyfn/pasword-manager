import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useVaultStore = defineStore('vault', () => {
  // --- STATE ---
  const passwords = ref([])
  const contexts = ref([])
  const searchQuery = ref('')

  // --- GETTERS ---
  // Automatically filters passwords when searchQuery changes
  const filteredPasswords = computed(() => {
    if (!searchQuery.value) return passwords.value
    return passwords.value.filter(p => 
      p.website.toLowerCase().includes(searchQuery.value.toLowerCase())
    )
  })

  // --- ACTIONS ---
  function setSearchQuery(query) {
    searchQuery.value = query
  }

  function addPasswordStub(passwordData) {
    // encryption logic here later
    console.log('Adding password:', passwordData)
  }

  return { passwords, contexts, searchQuery, filteredPasswords, setSearchQuery, addPasswordStub }
})