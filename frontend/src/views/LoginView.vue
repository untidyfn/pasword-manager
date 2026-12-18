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
          </div>

          <!-- Password -->
          <div class="mb-3">
            <label for="password" class="form-label">Password</label>
            <input type="password" id="password" class="form-control" :class="{ 'is-invalid': errors.password }"
              v-model="form.password" placeholder="Your password">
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

const isLoading = ref(false)

const form = reactive({
  login: '',
  password: '',
  remember: false
})

const errors = reactive({
  login: '',
  password: ''
})

const handleLogin = async () => {
  console.log('Logging in with:', form)
}
</script>

<style scoped>
.form-control {
  transition: border-color 0.2s ease-in-out, box-shadow 0.2s ease-in-out;
}
</style>