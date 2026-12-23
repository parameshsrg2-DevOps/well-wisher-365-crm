<template>
  <div class="fixed top-4 right-4 z-50 space-y-2">
    <div v-for="toast in toasts" :key="toast.id"
         class="max-w-xs w-full bg-white shadow-lg rounded-lg pointer-events-auto flex animate-slide-in">
      <div class="flex-1 w-0 p-4">
        <div class="font-medium text-gray-900">{{ toast.title }}</div>
        <p class="text-sm text-gray-500">{{ toast.message }}</p>
      </div>
      <button v-if="toast.onClose" @click="toast.onClose"
              class="flex-none p-4 text-gray-400 hover:text-gray-600">
        <span class="sr-only">Close</span>
        <svg class="h-5 w-5" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
        </svg>
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

interface Toast {
  id: string
  title: string
  message: string
  onClose?: () => void
}

const toasts = ref<Toast[]>([])

const showToast = (title: string, message: string, duration = 5000) => {
  const id = Date.now().toString()
  const toast: Toast = { id, title, message }
  toasts.value.push(toast)

  setTimeout(() => {
    toasts.value = toasts.value.filter(t => t.id !== id)
  }, duration)
}

defineExpose({ showToast, toasts })
</script>

<style scoped>
@keyframes slide-in {
  from {
    transform: translateX(100%);
    opacity: 0;
  }
  to {
    transform: translateX(0);
    opacity: 1;
  }
}
.animate-slide-in {
  animation: slide-in 0.3s ease-out;
}
</style>