<template>
  <div class="bg-white dark:bg-slate-800 rounded-lg shadow p-4">
    <div v-if="loading" class="h-48 flex items-center justify-center">
      <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-blue"></div>
    </div>
    <div v-else :ref="el => { chartRef = el; if (el && data.value) initChart() }" class="h-48"></div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

interface Props {
  data: {
    labels: string[]
    datasets: any[]
  }
  options?: any
  loading?: boolean
}

const props = withProps<Props>()
const chartRef = ref<HTMLDivElement | null>(null)
let chart: any = null

const initChart = () => {
  if (!chartRef.value || !props.data) return
  // Placeholder - in real implementation would use Chart.js
}

onUnmounted(() => {
  if (chart) chart.destroy()
})
</script>

<style scoped>
.primary-blue {
  color: #002F47;
}
</style>