<template>
  <Line :data="chartData" :options="chartOptions" />
</template>

<script setup lang="ts">
import { defineProps } from 'vue';
import { Line } from 'vue-chartjs';
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
  Filler,
} from 'chart.js';

ChartJS.register(
  Title,
  Tooltip,
  Legend,
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
  Filler
);

interface Props {
  data: any;
  options?: any;
}

const props = defineProps<Props>();

const chartData = computed(() => props.data);

const defaultOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: false,
    },
    tooltip: {
      mode: 'index',
      intersect: false,
    },
  },
  scales: {
    x: {
      grid: {
        display: false,
      },
      ticks: {
        color: '#64748b',
        font: {
          size: 11,
        },
      },
    },
    y: {
      grid: {
        color: 'rgba(0, 0, 0, 0.05)',
      },
      ticks: {
        color: '#64748b',
        font: {
          size: 11,
        },
        callback: (value: any) => `₹${value / 1000}k`,
      },
    },
  },
  interaction: {
    intersect: false,
    mode: 'nearest',
    axis: 'x',
  },
  elements: {
    line: {
      tension: 0.4,
    },
    point: {
      radius: 4,
      hoverRadius: 6,
      backgroundColor: '#2563eb',
      borderColor: '#2563eb',
    },
  },
};

const chartOptions = computed(() => ({
  ...defaultOptions,
  ...props.options,
}));

import { computed } from 'vue';
</script>

<style scoped>
:deep(.chartjs-container) {
  position: relative;
}
</style>