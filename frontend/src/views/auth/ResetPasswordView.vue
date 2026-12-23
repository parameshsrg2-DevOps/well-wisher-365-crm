<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8">
      <div>
        <h2 class="mt-6 text-center text-3xl font-extrabold text-gray-900">
          Reset your password
        </h2>
        <p class="mt-2 text-center text-sm text-gray-600">
          Enter your new password below.
        </p>
      </div>
      <form @submit.prevent="handleSubmit" class="mt-8 space-y-6">
        <div class="rounded-md shadow-sm -space-y-px">
          <div>
            <label for="password" class="sr-only">New password</label>
            <input id="password" v-model="password" type="password" autocomplete="new-password" required
                   class="appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-top focus:outline-none focus:ring-primary-blue focus:border-primary-blue focus:z-10 sm:text-sm"
                   placeholder="New password" />
          </div>
          <div>
            <label for="confirm_password" class="sr-only">Confirm new password</label>
            <input id="confirm_password" v-model="confirmPassword" type="password" autocomplete="new-password" required
                   class="appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-bottom focus:outline-none focus:ring-primary-blue focus:border-primary-blue focus:z-10 sm:text-sm"
                   placeholder="Confirm new password" />
          </div>
        </div>

        <div>
          <button type="submit" :disabled="loading"
                  class="group relative w-full flex justify-center py-2 px-4 border border-transparent text-sm font-medium rounded-md text-white bg-primary-blue hover:bg-opacity-90 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-blue disabled:opacity-50">
            <span v-if="loading">Resetting password...</span>
            <span v-else>Reset Password</span>
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const password = ref('')
const confirmPassword = ref('')
const loading = ref(false)

const handleSubmit = async () => {
  if (password.value !== confirmPassword.value) {
    alert('Passwords do not match')
    return
  }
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
.rounded-top {
  border-radius: 0.375rem 0.375rem 0 0;
}
.rounded-bottom {
  border-radius: 0 0 0.375rem 0.375rem;
}
.focus\:ring-primary-blue {
  --tw-ring-color: var(--primary-blue);
}
.disabled\:opacity-50 {
  opacity: 0.5;
}
</style>