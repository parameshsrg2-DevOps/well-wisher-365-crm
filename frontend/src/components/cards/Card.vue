<template>
  <div class="card">
    <div v-if="header" class="px-6 py-4 border-b border-gray-200 dark:border-slate-700">
      <slot name="header" />
    </div>
    <div class="px-6 py-4">
      <slot />
    </div>
  </div>
</template>

<script setup lang="ts">
interface Props {
  header?: boolean;
}

defineProps<Props>();
</script>

<style scoped>
@layer utilities {
  .card {
    @apply bg-white dark:bg-slate-900 rounded-xl shadow-md border border-gray-200 dark:border-slate-700 overflow-hidden;
  }
}
</style>