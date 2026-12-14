<template>
  <div class="d-flex align-items-center justify-content-center min-vh-100 bg-light">
    <div class="card shadow-sm border-0" style="width: 100%; max-width: 450px;">
      <div class="card-body p-4 p-md-5">
        <h2 class="card-title text-center mb-4 fw-bold text-dark">Create Account</h2>

        <form @submit.prevent="handleRegister">

          <!-- Username -->
          <div class="mb-3">
            <label for="username" class="form-label">Username</label>
            <input type="text" id="username" class="form-control" :class="{ 'is-invalid': errors.username }"
              v-model="form.username" placeholder="Choose a username">
            <div class="invalid-feedback">{{ errors.username }}</div>
          </div>

          <!-- Email -->
          <div class="mb-3">
            <label for="email" class="form-label">Email Address</label>
            <input type="email" id="email" class="form-control" :class="{ 'is-invalid': errors.email }"
              v-model="form.email" placeholder="name@example.com">
            <div class="invalid-feedback">{{ errors.email }}</div>
          </div>

          <!-- Password -->
          <div class="mb-3">
            <label for="password" class="form-label">Password</label>
            <input type="password" id="password" class="form-control" :class="{ 'is-invalid': errors.password }"
              v-model="form.password" placeholder="At least 12 characters">
            <div class="invalid-feedback">{{ errors.password }}</div>
          </div>

          <!-- Confirm Password -->
          <div class="mb-4">
            <label for="confirmPassword" class="form-label">Confirm Password</label>
            <input type="password" id="confirmPassword" class="form-control"
              :class="{ 'is-invalid': errors.confirmPassword }" v-model="form.confirmPassword"
              placeholder="Re-enter your password">
            <div class="invalid-feedback">{{ errors.confirmPassword }}</div>
          </div>

          <!-- Submit Button with Loading State -->
          <button type="submit" class="btn btn-primary w-100 py-2 fw-bold mb-3" :disabled="isLoading">
            <span v-if="isLoading" class="spinner-border spinner-border-sm me-2" role="status"
              aria-hidden="true"></span>
            {{ isLoading ? 'Creating Account...' : 'Register' }}
          </button>

          <div class="text-center">
            <p class="mb-0 text-muted">
              Already have an account?
              <router-link to="/login" class="text-decoration-none fw-bold">Log in</router-link>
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
import { useUiStore } from '@/stores'
import apiClient from '@/api/client'

const router = useRouter()
const uiStore = useUiStore()
const isLoading = ref(false)

const form = reactive({
  username: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const errors = reactive({
  username: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const clearErrors = () => {
  errors.username = ''
  errors.email = ''
  errors.password = ''
  errors.confirmPassword = ''
}

const validateForm = () => {
  clearErrors()
  let isValid = true
  if (!form.username.trim()) { errors.username = 'Username is required.'; isValid = false }
  if (!form.email.trim()) { errors.email = 'Email is required.'; isValid = false }
  else if (!/\S+@\S+\.\S+/.test(form.email)) { errors.email = 'Please enter a valid email address.'; isValid = false }
  if (!form.password) { errors.password = 'Password is required.'; isValid = false }
  else if (form.password.length < 12) { errors.password = 'Password must be at least 12 characters.'; isValid = false }
  if (form.password !== form.confirmPassword) { errors.confirmPassword = 'Passwords do not match.'; isValid = false }
  return isValid
}

const handleRegister = async () => {
  if (!validateForm()) return

  isLoading.value = true
  clearErrors()

  try {
    const payload = {
      username: form.username,
      email: form.email,
      password: form.password,
      password_confirm: form.confirmPassword,
    }

    await apiClient.post('auth/register/', payload)

    uiStore.addNotification('Account created successfully! Please log in.', 'success')
    router.push('/login')

  } catch (error) {
    if (error.response && error.response.status === 400) {
      const apiErrors = error.response.data

      if (apiErrors.username) errors.username = apiErrors.username[0]
      if (apiErrors.email) errors.email = apiErrors.email[0]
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