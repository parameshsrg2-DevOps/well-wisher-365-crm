<template>
  <div class="bg-gray-50 min-h-screen pt-16 lg:pl-64">
    <main class="mx-auto max-w-7xl px-4 py-6">
      <div class="bg-white dark:bg-slate-800 rounded-lg shadow p-6">
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white mb-4">Quote Builder</h1>
        <div v-if="quote" class="space-y-4">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <p class="text-sm text-gray-500 dark:text-gray-400">Customer</p>
              <p class="font-medium text-gray-900 dark:text-white">{{ quote.customer_name }}</p>
            </div>
            <div>
              <p class="text-sm text-gray-500 dark:text-gray-400">Status</p>
              <p class="font-medium text-gray-900 dark:text-white">{{ quote.status }}</p>
            </div>
          </div>
        </div>
        <div v-else class="text-center py-8">
          <p class="text-gray-500 dark:text-gray-400">Loading quote...</p>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

interface Quote {
  id: string
  customer_name: string
  status: string
}

const quote = ref<Quote | null>(null)

// TODO: Implement quote builder logic
</script>

<style scoped>
.primary-blue {
  color: #002F47;
}
</style>