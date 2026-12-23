<template>
  <div ref="chartContainer" class="w-full h-64"></div>
</template>

<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount, computed } from 'vue';
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  ArcElement,
} from 'chart.js';

ChartJS.register(
  Title,
  Tooltip,
  Legend,
  ArcElement
);

interface Props {
  data: Record<string, number>;
  labels: string[];
  options?: any;
}

const props = defineProps<Props>();

const chartContainer = ref<HTMLElement | null>(null);
let chartInstance: any = null;

const chartData = computed(() => ({
  labels: props.labels,
  datasets: [
    {
      data: Object.values(props.data),
      backgroundColor: [
        '#3b82f6',
        '#10b981',
        '#f59e0b',
        '#8b5cf6',
        '#ec754d',
        '#06b6d4',
        '#8b5cf6',
      ],
      borderWidth: 0,
      hoverOffset: 12,
    },
  ],
}));

const defaultOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: true,
      position: 'bottom',
      labels: {
        padding: 20,
        usePointStyle: true,
        pointStyle: 'circle',
        font: {
          size: 12,
        },
      },
    },
    tooltip: {
      callbacks: {
        label: (context: any) => `${context.label}: ${context.parsed}`,
      },
    },
  },
};

const chartOptions = computed(() => ({
  ...defaultOptions,
  ...props.options,
}));

onMounted(() => {
  if (chartContainer.value) {
    chartInstance = new ChartJS(chartContainer.value, {
      type: 'pie',
      data: chartData.value,
      options: chartOptions.value,
    });
  }
});

onBeforeUnmount(() => {
  if (chartInstance) {
    chartInstance.destroy();
  }
});
</script>

<style scoped>
@layer utilities {
  :deep(.chartjs-container) {
    position: relative;
  }
}
</style>