<template>
  <div class="bg-gray-50 min-h-screen pt-16 lg:pl-64">
    <main class="mx-auto max-w-7xl px-4 py-6">
      <div class="bg-white dark:bg-slate-800 rounded-lg shadow p-6">
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white mb-4">Technician Profile</h1>
        <div v-if="technician" class="space-y-4">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <p class="text-sm text-gray-500 dark:text-gray-400">Name</p>
              <p class="font-medium text-gray-900 dark:text-white">{{ technician.name }}</p>
            </div>
            <div>
              <p class="text-sm text-gray-500 dark:text-gray-400">Email</p>
              <p class="font-medium text-gray-900 dark:text-white">{{ technician.email }}</p>
            </div>
            <div>
              <p class="text-sm text-gray-500 dark:text-gray-400">Phone</p>
              <p class="font-medium text-gray-900 dark:text-white">{{ technician.phone }}</p>
            </div>
            <div>
              <p class="text-sm text-gray-500 dark:text-gray-400">Status</p>
              <p class="font-medium text-gray-900 dark:text-white">{{ technician.status }}</p>
            </div>
          </div>
        </div>
        <div v-else class="text-center py-8">
          <p class="text-gray-500 dark:text-gray-400">Loading technician...</p>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'

interface Technician {
  id: string
  name: string
  email: string
  phone: string
  status: string
}

const route = useRoute()
const technician = ref<Technician | null>(null)

onMounted(async () => {
  const id = route.params.id as string
  // TODO: Fetch technician data
})
</script>

<style scoped>
.primary-blue {
  color: #002F47;
}
</style>