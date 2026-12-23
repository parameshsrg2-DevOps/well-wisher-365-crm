<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Settings</h1>
        <p class="text-gray-500 dark:text-gray-400">
          Application settings and configuration.
        </p>
      </div>

      <div class="flex items-center gap-3">
        <button
          @click="navigateTo('/settings/users')"
          class="inline-flex items-center gap-2 rounded-md bg-primary-600 px-4 py-2 text-sm font-medium text-white shadow-sm hover:bg-primary-700 dark:bg-primary-500 dark:text-primary-100 dark:hover:bg-primary-400 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-2"
        >
          <svg class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
          </svg>
          Users
        </button>
        <button
          @click="navigateTo('/settings/integrations')"
          class="inline-flex items-center gap-2 rounded-md bg-secondary-600 px-4 py-2 text-sm font-medium text-white shadow-sm hover:bg-secondary-700 dark:bg-secondary-500 dark:text-secondary-100 dark:hover:bg-secondary-400 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-secondary-500 focus-visible:ring-offset-2"
        >
          <svg class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2m2 4h10a2 2 0 002-2v-6a2 2 0 00-2-2h-2m0 0H5a2 2 0 00-2 2v6a2 2 0 002 2h2m2-4h10a2 2 0 002-2v-6a2 2 0 00-2-2h-2m16 0a2 2 0 012 2v6a2 2 0 01-2 2h-2m0 0H9a2 2 0 01-2-2v-6a2 2 0 012-2h2m0 0v6m0-12H5m16 0a2 2 0 012 2v6a2 2 0 01-2 2h-2m0 0H9a2 2 0 01-2-2v-6a2 2 0 012-2h2m0 0v6m0-12H5m3-3h-3m3 3h-3M5 18h2m0 0h2m0 0v2m0 0v2m0 0m2.718-2.718l2.718 2.718L5 21l2.718-2.718L7.718 18l2.718 2.718m0 0l2.718 2.718m-2.718-2.718l-2.718-2.718m2.718-5.436l2.718 2.718m-2.718-2.718l-2.718 2.718M7.718 7.718l2.718 2.718m-2.718-2.718l-2.718-2.718m2.718-5.436l2.718-2.718M15 7a2 2 0 11-4 0 2 2 0 014 0z" />
          </svg>
          Integrations
        </button>
      </div>
    </div>

    <!-- Settings Content -->
    <div class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
      <p class="text-sm text-gray-500 dark:text-gray-400 mb-4">
        Settings configuration is under development. Please check back later for available options.
      </p>

      <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
        <div class="p-4 bg-gray-50 dark:bg-slate-700 rounded-lg">
          <h3 class="font-medium text-gray-900 dark:text-white mb-2">General</h3>
          <p class="text-xs text-gray-500 dark:text-gray-400">Application settings, branding, and preferences.</p>
        </div>
        <div class="p-4 bg-gray-50 dark:bg-slate-700 rounded-lg">
          <h3 class="font-medium text-gray-900 dark:text-white mb-2">Users</h3>
          <p class="text-xs text-gray-500 dark:text-gray-400">User management and permissions.</p>
        </div>
        <div class="p-4 bg-gray-50 dark:bg-slate-700 rounded-lg">
          <h3 class="font-medium text-gray-900 dark:text-white mb-2">Integrations</h3>
          <p class="text-xs text-gray-500 dark:text-gray-400">Third-party service integrations.</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

// Navigation methods
const navigateTo = (path: string) => {
  router.push(path)
}
</script>

<style scoped>
</style>