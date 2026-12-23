<template>
  <div class="min-h-screen bg-gray-50">
    <Header v-if="showHeader" />
    <Sidebar v-if="showSidebar" />

    <main class="pt-16 lg:pl-64">
      <Breadcrumbs v-if="showBreadcrumbs" />
      <div class="mx-auto max-w-7xl px-4 py-6">
        <router-view />
      </div>
    </main>

    <ToastContainer />
    <ConfirmDialog />
    <Loader />
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useAuth } from '@/composables'
import Header from '@/components/layout/Header.vue'
import Sidebar from '@/components/layout/Sidebar.vue'
import Breadcrumbs from '@/components/layout/Breadcrumbs.vue'
import ToastContainer from '@/components/ui/Toast.vue'
import ConfirmDialog from '@/components/ui/ConfirmDialog.vue'
import Loader from '@/components/ui/Loader.vue'

const { isAuthenticated } = useAuth()

const showHeader = computed(() => isAuthenticated.value)
const showSidebar = computed(() => isAuthenticated.value)
const showBreadcrumbs = computed(() => isAuthenticated.value)
</script>

<style lang="scss">
/* Custom scrollbar */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 4px;
}

::-webkit-scrollbar-thumb {
  background: #c1c1c1;
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: #a8a8a8;
}

/* Smooth transitions */
* {
  transition-property: color, background-color, border-color;
  transition-time: 150ms;
  transition-timing-function: ease-in-out;
}
</style>