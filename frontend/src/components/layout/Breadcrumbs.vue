<template>
  <nav class="flex items-center space-x-2 mb-6" aria-label="Breadcrumb">
    <ol class="inline-flex items-center space-x-2">
      <li v-for="(item, index) in breadcrumbs" :key="index" class="flex items-center">
        <router-link
          v-if="index < breadcrumbs.length - 1"
          :to="item.path"
          class="text-sm text-gray-500 hover:text-gray-900 dark:text-gray-400 dark:hover:text-gray-500"
        >
          {{ item.label }}
        </router-link>
        <svg
          v-else
          v-if="!item.isLast"
          class="w-4 h-4 text-gray-400"
          fill="currentColor"
          viewBox="0 0 24 24"
        >
          <path
            fill="currentColor"
            d="M5.636 3.804a1 1 0 0 1 1.108 1.037l1 5.927a1 1 0 0 1-.308.784L9.17 12.5a1 1 0 0 1 .07.405v4.816a1 1 0 0 0 1 1h2.126a1 1 0 0 0 1-1v-4.815a1 1 0 0 1 .07-.405l1.912-1.646a1 1 0 0 1 .442-.29l2.518-.41a1 1 0 0 1 1.037 1.037v.41a1 1 0 0 1-1.037 1.037h-2.186a1 1 0 0 1-1-1V10.7a1 1 0 0 1-.07-.405L6.97 8.05a1 1 0 0 1 .308-.784l4.38-1.752a1 1 0 0 1 1 .29l2.197 1.896a1 1 0 0 1 .442.29l2.518-.41a1 1 0 0 1 1.037 1.037v.41a1 1 0 0 1-1.037 1.037h-2.186a1 1 0 0 1-1-1V9.4a1 1 0 0 1-.07-.405L6.97 6.754a1 1 0 0 1 .308-.784l4.38-1.752a1 1 0 0 1 1 .29l2.197 1.896a1 1 0 0 1 .442.29l1.374-5.132a1 1 0 0 0-1.704-.965"
            class="fill-current"
          />
        </svg>
        <span
          v-if="index < breadcrumbs.length - 1"
          class="text-sm text-gray-400 dark:text-gray-500"
        >
          /
        </span>
      </li>
    </ol>
  </nav>
</template>

<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute, createRouter, createWebHistory } from 'vue-router'

const route = useRoute()

const breadcrumbs = computed(() => {
  const items = [{ label: 'Dashboard', path: '/dashboard' }]

  if (route.name && route.name !== 'Dashboard') {
    const pathParts = route.path.split('/').filter(Boolean)

    let currentPath = ''
    pathParts.forEach((part) => {
      currentPath += `/${part}`

      // Convert to readable label
      const label = part.charAt(0).toUpperCase() + part.slice(1).replace(/-/g, ' ')

      items.push({ label, path: currentPath })
    })
  }

  // Mark last item
  const lastIdx = items.length - 1
  return items.map((item, idx) => ({
    ...item,
    isLast: idx === lastIdx
  }))
})
</script>

<style scoped>
</style>