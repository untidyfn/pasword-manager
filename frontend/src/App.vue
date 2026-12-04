<template>
  <div id="app">
    <RouterView />
  </div>
</template>

<script setup>
import { RouterView } from 'vue-router'
import { useAuthStore, useVaultStore, useUiStore } from './stores'

const auth = useAuthStore()
const vault = useVaultStore()
const ui = useUiStore()
console.log("Stores loaded!", auth.isAuthenticated, vault.passwords.length, ui.isModalOpen)
</script>

<style>

body {
  margin: 0;
  font-family: sans-serif;
}

</style>