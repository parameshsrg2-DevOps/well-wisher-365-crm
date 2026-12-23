<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8">
      <div>
        <h2 class="mt-6 text-center text-3xl font-extrabold text-gray-900">
          Forgot your password?
        </h2>
        <p class="mt-2 text-center text-sm text-gray-600">
          Enter your email address and we'll send you a link to reset your password.
        </p>
      </div>
      <form @submit.prevent="handleSubmit" class="mt-8 space-y-6">
        <div>
          <label for="email" class="sr-only">Email address</label>
          <input id="email" v-model="email" type="email" autocomplete="email" required
                 class="appearance-none rounded-md relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 focus:outline-none focus:ring-primary-blue focus:border-primary-blue focus:z-10 sm:text-sm"
                 placeholder="Email address" />
        </div>

        <div>
          <button type="submit" :disabled="loading"
                  class="group relative w-full flex justify-center py-2 px-4 border border-transparent text-sm font-medium rounded-md text-white bg-primary-blue hover:bg-opacity-90 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-blue disabled:opacity-50">
            <span v-if="loading">Sending reset link...</span>
            <span v-else>Send Reset Link</span>
          </button>
        </div>
      </form>
      <div class="text-center">
        <router-link to="/login" class="text-sm font-medium text-primary-blue hover:text-primary-blue-dark">
          Back to sign in
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const email = ref('')
const loading = ref(false)

const handleSubmit = async () => {
  loading.value = true
  // TODO: Implement password reset logic
  loading.value = false
}
</script>

<style scoped>
:root {
  --primary-blue: #002F47;
}
.text-primary-blue {
  color: var(--primary-blue);
}
.bg-primary-blue {
  background-color: var(--primary-blue);
}
.border-primary-blue {
  border-color: var(--primary-blue);
}
.focus\:ring-primary-blue {
  --tw-ring-color: var(--primary-blue);
}
.disabled\:opacity-50 {
  opacity: 0.5;
}
</style>