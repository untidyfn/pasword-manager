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
    
  </template>