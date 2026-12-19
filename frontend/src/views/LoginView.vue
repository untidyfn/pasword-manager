<template>
  <div class="d-flex align-items-center justify-content-center min-vh-100 bg-light">
    <div class="card shadow-sm border-0" style="width: 100%; max-width: 450px;">
      <div class="card-body p-4 p-md-5">
        <h2 class="card-title text-center mb-4 fw-bold text-dark">Log In</h2>

        <form @submit.prevent="handleLogin">

          <!-- Face ID -->
          <button type="button" class="btn btn-secondary w-100 py-2 fw-bold mb-3" disabled>
            Log in with Face ID
          </button>

          <!-- Login -->
          <div class="mb-3">
            <label for="login" class="form-label">Username/Email</label>
            <input type="text" id="login" class="form-control" :class="{ 'is-invalid': errors.login }"
              v-model="form.login" placeholder="Username or email">
            <div class="invalid-feedback">{{ errors.login }}</div>
          </div>

          <!-- Password -->
          <div class="mb-3">
            <label for="password" class="form-label">Password</label>
            <input type="password" id="password" class="form-control" :class="{ 'is-invalid': errors.password }"
              v-model="form.password" placeholder="Your password">
            <div class="invalid-feedback">{{ errors.password }}</div>
          </div>

          <!-- Remember -->
          <div class="mb-3">
            <input class="form-check-input me-2" type="checkbox" value="" id="remember"
            v-model="form.remember">
            <label class="form-check-label" for="remember">
              Remember me in this device
            </label>
          </div>

          <!-- Submit Button with Loading State -->
          <button type="submit" class="btn btn-primary w-100 py-2 fw-bold mb-3" :disabled="isLoading">
            <span v-if="isLoading" class="spinner-border spinner-border-sm me-2" role="status"
              aria-hidden="true"></span>
            {{ isLoading ? 'Logging In...' : 'Log In' }}
          </button>

          <div class="text-center">
            <p class="mb-0 text-muted">
              Don't have an account?
              <router-link to="/register" class="text-decoration-none fw-bold">Register</router-link>
            </p>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUiStore, useAuthStore } from '@/stores'
import apiClient from '@/api/client'

const router = useRouter()
const uiStore = useUiStore()
const authStore = useAuthStore()
const isLoading = ref(false)

const form = reactive({
  login: '',
  password: '',
  remember: false,
})

const errors = reactive({
  login: '',
  password: '',
})

const clearErrors = () => {
  errors.login = ''
  errors.password = ''
}

const validateForm = () => {
  clearErrors()
  let isValid = true
  if (!form.login.trim()) { errors.login = 'Login is required.'; isValid = false }
  if (!form.password) { errors.password = 'Password is required.'; isValid = false }

  return isValid
}

const handleLogin = async () => {
  if (!validateForm()) return

  isLoading.value = true
  clearErrors()

  try {

    const response = await apiClient.post('auth/login/', form)

    uiStore.addNotification('Logged in successfully!', 'success')
    authStore.setToken(response.data.access_token)
    router.push('/dashboard')

  } catch (error) {
    if (error.response && error.response.status === 401) {
      errors.login = error.response.data.error || 'Invalid username or password.'
      errors.password = error.response.data.error || 'Invalid username or password.'
    } else if (error.response && error.response.status === 400) {
      const apiErrors = error.response.data
      if (apiErrors.username) errors.login = apiErrors.username[0]
      if (apiErrors.password) errors.password = apiErrors.password[0]
      if (apiErrors.non_field_errors) {
        uiStore.addNotification(apiErrors.non_field_errors[0], 'danger')
      }
    } else {
      uiStore.addNotification('An unexpected network error occurred.', 'danger')
    }
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
.form-control {
  transition: border-color 0.2s ease-in-out, box-shadow 0.2s ease-in-out;
}
</style>