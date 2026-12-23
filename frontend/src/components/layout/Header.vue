<template>
  <header class="fixed top-0 z-40 flex w-full items-center gap-4 border-b border-gray-200 bg-white px-6 py-3 dark:border-slate-700 dark:bg-slate-900 lg:px-8">
    <div class="ml-4 flex lg:hidden">
      <button
        @click="toggleSidebar"
        type="button"
        class="flex size-10 shrink-0 items-center justify-center rounded-lg text-gray-500 hover:text-gray-900 dark:text-gray-400 dark:hover:text-gray-500 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-2"
      >
        <svg class="size-6" data-slot="icon" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
          <path
            fill="currentColor"
            d="M3 18h18v-2H3v2ZM3 6v2h18V6H3ZM3 12v2h18v-2H3Z"
          />
        </svg>
      </button>
    </div>

    <div class="flex-1 flex-row-reverse items-center justify-between gap-2 md:gap-4 lg:flex-row lg:justify-between">
      <div class="flex items-center gap-4">
        <div class="hidden md:block">
          <SearchBar />
        </div>
      </div>

      <div class="flex items-center gap-4">
        <NotificationsDropdown />
        <UserMenu />
      </div>
    </div>
  </header>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const sidebarOpen = ref(false)

const toggleSidebar = () => {
  sidebarOpen.value = !sidebarOpen.value
}

defineExpose({ toggleSidebar, sidebarOpen })
</script>