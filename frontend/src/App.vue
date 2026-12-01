   <script setup>
  import { ref } from 'vue'
  import axios from 'axios'

  // This holds the message from Django
  const message = ref('Waiting for Django...')
  const isError = ref(false)

  const testConnection = async () => {
    try {
      // Ask Django for the message
      const response = await axios.get('http://localhost:8000/api/ping/')
      message.value = response.data.message
      isError.value = false
    } catch (error) {
      message.value = 'Error: Could not connect to Django.'
      isError.value = true
      console.error(error)
    }
  }
</script>

   <template>
    <div style="text-align: center; margin-top: 50px; font-family: sans-serif;">
      <h1>Vue + Django Password Manager</h1>

      <button @click="testConnection" style="padding: 10px 20px; font-size: 16px; cursor: pointer;">
        Test Connection
      </button>

      <p :style="{ color: isError ? 'red' : 'green', marginTop: '20px' }">
        {{ message }}
      </p>
    </div>
  </template>