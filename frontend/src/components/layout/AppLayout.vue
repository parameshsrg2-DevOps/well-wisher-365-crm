<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Mobile sidebar overlay -->
    <div v-if="showMobileSidebar" class="fixed inset-0 z-40 lg:hidden" @click="closeSidebar">
      <div class="absolute inset-0 bg-black/20 backdrop-blur-sm" />
      <div class="relative ml-0 w-64 h-full bg-white shadow-xl">
        <SidebarContent @click="closeSidebar" />
      </div>
    </div>

    <!-- Desktop sidebar -->
    <aside class="hidden lg:fixed lg:inset-y-0 lg:z-50 lg:flex lg:w-64 lg:flex-col lg:bg-white lg:border-r lg:border-gray-200">
      <SidebarContent />
    </aside>

    <!-- Main content -->
    <div class="lg:pl-64">
      <Header />

      <main class="pt-16">
        <div class="mx-auto max-w-7xl px-4 py-6">
          <slot />
        </div>
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import Header from './Header.vue'
import SidebarContent from './Sidebar.vue'

const showMobileSidebar = ref(false)

const closeSidebar = () => {
  showMobileSidebar.value = false
}

const toggleSidebar = () => {
  showMobileSidebar.value = !showMobileSidebar.value
}

defineExpose({ toggleSidebar, closeSidebar })
</script>