<template>
  <!-- Centered Card Layout -->
  <div class="d-flex align-items-center justify-content-center min-vh-100 bg-light">
    <div class="card shadow-sm border-0" style="width: 100%; max-width: 450px;">
      <div class="card-body p-4 p-md-5">
        <h2 class="card-title text-center mb-4 fw-bold text-dark">Create Account</h2>

        <!-- @submit.prevent stops the page from reloading -->
        <form @submit.prevent="handleRegister">
          
          <!-- Username -->
          <div class="mb-3">
            <label for="username" class="form-label fw-semibold">Username</label>
            <input 
              type="text" 
              id="username" 
              class="form-control" 
              :class="{ 'is-invalid': errors.username }"
              v-model="form.username" 
              placeholder="Choose a username"
            >
            <div class="invalid-feedback">{{ errors.username }}</div>
          </div>

          <!-- Email -->
          <div class="mb-3">
            <label for="email" class="form-label fw-semibold">Email Address</label>
            <input 
              type="email" 
              id="email" 
              class="form-control" 
              :class="{ 'is-invalid': errors.email }"
              v-model="form.email" 
              placeholder="name@example.com"
            >
            <div class="invalid-feedback">{{ errors.email }}</div>
          </div>

          <!-- Password -->
          <div class="mb-3">
            <label for="password" class="form-label fw-semibold">Password</label>
            <input 
              type="password" 
              id="password" 
              class="form-control" 
              :class="{ 'is-invalid': errors.password }"
              v-model="form.password" 
              placeholder="At least 12 characters"
            >
            <div class="invalid-feedback">{{ errors.password }}</div>
          </div>

          <!-- Confirm Password -->
          <div class="mb-4">
            <label for="confirmPassword" class="form-label fw-semibold">Confirm Password</label>
            <input 
              type="password" 
              id="confirmPassword" 
              class="form-control" 
              :class="{ 'is-invalid': errors.confirmPassword }"
              v-model="form.confirmPassword" 
              placeholder="Re-enter your password"
            >
            <div class="invalid-feedback">{{ errors.confirmPassword }}</div>
          </div>

          <!-- Submit Button -->
          <button type="submit" class="btn btn-primary w-100 py-2 fw-bold mb-3">
            Register
          </button>

          <!-- Login Link -->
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
import { reactive } from 'vue'

// Reactive state for the form fields
const form = reactive({
  username: '',
  email: '',
  password: '',
  confirmPassword: ''
})

// Reactive state for validation errors
const errors = reactive({
  username: '',
  email: '',
  password: '',
  confirmPassword: ''
})

// Helper to clear errors when the user starts typing again
const clearErrors = () => {
  errors.username = ''
  errors.email = ''
  errors.password = ''
  errors.confirmPassword = ''
}

// The Validation Logic
const validateForm = () => {
  clearErrors()
  let isValid = true

  if (!form.username.trim()) {
    errors.username = 'Username is required.'
    isValid = false
  }

  if (!form.email.trim()) {
    errors.email = 'Email is required.'
    isValid = false
  } else if (!/\S+@\S+\.\S+/.test(form.email)) {
    // Simple regex to check for basic email format
    errors.email = 'Please enter a valid email address.'
    isValid = false
  }

  if (!form.password) {
    errors.password = 'Password is required.'
    isValid = false
  } else if (form.password.length < 12) {
    errors.password = 'Password must be at least 12 characters.'
    isValid = false
  } else if (!/[A-Z]/.test(form.password)) {
    errors.password = 'Password must have at least 1 capital letter.'
    isValid = false
  } else if (!/[0-9]/.test(form.password)) {
    errors.password = 'Password must be at least 1 number.'
    isValid = false
  } else if (!/[!@#$%^&*]/.test(form.password)) {
    errors.password = 'Password must be at least 1 special symbol.'
    isValid = false
  }

  if (form.password !== form.confirmPassword) {
    errors.confirmPassword = 'Passwords do not match.'
    isValid = false
  }

  return isValid
}

// The Submit Handler
const handleRegister = () => {
  if (validateForm()) {

  }
}
</script>

<style scoped>
.form-control {
  transition: border-color 0.2s ease-in-out, box-shadow 0.2s ease-in-out;
}
</style>