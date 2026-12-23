<template>
  <teleport to="body">
    <div v-if="isVisible" class="fixed inset-0 z-50 overflow-y-auto">
      <div class="flex items-center justify-center min-h-screen pt-4 pb-20 text-center sm:p-4">
        <div class="relative inline-block w-full max-w-md p-6 bg-white rounded-lg shadow-xl">
          <div class="mb-4 text-center">
            <svg class="mx-auto h-12 w-12 text-red-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
            </svg>
            <h3 class="mt-2 text-lg font-medium text-gray-900">{{ title }}</h3>
            <p class="mt-2 text-sm text-gray-500">{{ message }}</p>
          </div>
          <div class="flex justify-center space-x-4">
            <button @click="$emit('cancel')" class="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 rounded hover:bg-gray-200">
              Cancel
            </button>
            <button @click="$emit('confirm')" class="px-4 py-2 text-sm font-medium text-white bg-red-600 rounded hover:bg-red-700">
              Confirm
            </button>
          </div>
        </div>
      </div>
    </div>
  </teleport>
</template>

<script setup lang="ts">
defineProps<{
  title?: string,
  message?: string,
  isVisible: boolean
}>()

defineEmits<{
  (e: 'confirm'): void
  (e: 'cancel'): void
}>()
</script>