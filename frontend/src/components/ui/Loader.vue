<template>
  <div v-if="isVisible" class="fixed inset-0 z-50 bg-black bg-opacity-50 flex items-center justify-center">
    <div class="bg-white rounded-lg p-8">
      <div class="animate-spin rounded-full h-12 w-12 border-4 border-gray-200 border-t-primary-blue"></div>
      <p class="mt-4 text-sm text-gray-600">{{ text }}</p>
    </div>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  isVisible: boolean,
  text?: string
}>()
</script>

<style scoped>
.border-t-primary-blue {
  border-top-color: #002F47;
}
</style>