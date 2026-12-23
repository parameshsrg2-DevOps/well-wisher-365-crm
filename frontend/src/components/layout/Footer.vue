<template>
  <footer class="bg-white dark:bg-slate-900 border-t border-gray-200 dark:border-slate-700 mt-auto">
    <div class="px-4 lg:px-8 py-4">
      <div class="flex items-center justify-between text-sm text-gray-500 dark:text-gray-400">
        <div class="flex items-center gap-4">
          <p>&copy; {{ currentYear }} Well Wisher 365. All rights reserved.</p>
          <div class="hidden md:flex items-center gap-2">
            <a href="#" class="hover:text-gray-900 dark:hover:text-white transition-colors">Privacy</a>
            <span>|</span>
            <a href="#" class="hover:text-gray-900 dark:hover:text-white transition-colors">Terms</a>
            <span>|</span>
            <a href="#" class="hover:text-gray-900 dark:hover:text-white transition-colors">Support</a>
          </div>
        </div>
        <div class="flex items-center gap-2">
          <span class="text-xs">Version:</span>
          <span class="font-mono bg-gray-100 dark:bg-slate-800 px-2 py-0.5 rounded">1.0.0</span>
        </div>
      </div>
    </div>
  </footer>
</template>

<script setup lang="ts">
import { computed } from 'vue';

const currentYear = computed(() => new Date().getFullYear());
</script>

<style scoped>
@layer utilities {
  footer {
    position: sticky;
    bottom: 0;
  }
}
</style>