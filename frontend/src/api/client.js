import axios from 'axios'
import { useAuthStore } from '@/stores' 

const apiClient = axios.create({
  baseURL: 'http://localhost:8000/api/', // The root URL for all requests
  withCredentials: true,
  headers: {
    'Content-Type': 'application/json',
  },
})

apiClient.interceptors.request.use(
  (config) => {
    const authStore = useAuthStore()
    
    if (authStore.accessToken) {
      config.headers.Authorization = `Bearer ${authStore.accessToken}`
    }
    
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

apiClient.interceptors.response.use(
  (response) => {
    return response
  },
  (error) => {
    if (error.response && error.response.status === 401) {
      console.warn('401 Unauthorized detected. Token might be expired.')
      // TODO: Later call authStore.refreshToken() here.
    }
    
    return Promise.reject(error)
  }
)

export default apiClient