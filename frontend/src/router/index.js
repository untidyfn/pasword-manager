import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores'

const routes = [
  { 
    path: '/',
    name: 'landing',   
    component: () => import('@/views/LandingView.vue') 
  },
  { 
    path: '/login',
    name: 'login',
    component: () => import('@/views/LoginView.vue') 
  },
  { 
    path: '/register',
    name: 'register',
    component: () => import('@/views/RegisterView.vue') 
  },
  { 
    path: '/dashboard',
    name: 'dashboard',
    component: () => import('@/views/DashboardView.vue'),
    meta: { requiresAuth: true }
  },
  { 
    path: '/vault',
    name: 'vault',
    component: () => import('@/views/VaultView.vue'),
    meta: { requiresAuth: true }
  },
  { 
    path: '/settings',
    name: 'settings',
    component: () => import('@/views/SettingsView.vue'),
    meta: { requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
})

router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()

  if (authStore.isAuthChecking) {
    return next()
  }

  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next({ name: 'login' })
  } 
  else if ((to.name === 'login' || to.name === 'register') && authStore.isAuthenticated) {
    next({ name: 'dashboard' })
  } 
  else {
    next()
  }
})

export default router