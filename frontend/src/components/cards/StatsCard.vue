<template>
  <div class="stats-card">
    <div class="flex items-center justify-between">
      <div class="flex-1">
        <p class="text-xs font-medium text-gray-500 dark:text-gray-400 mb-1">{{ title }}</p>
        <p class="text-2xl font-bold text-gray-900 dark:text-white">{{ formattedValue }}</p>
        <div v-if="showChange" class="flex items-center gap-1 mt-2">
          <span :class="changeClass">{{ change }}</span>
          <span class="text-xs text-gray-500 dark:text-gray-400">vs last {{ period }}</span>
        </div>
      </div>
      <div :class="iconClass">
        <component :is="icon" class="w-6 h-6" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, defineProps } from 'vue';
import {
  ClipboardDocumentListIcon,
  QueueListIcon,
  CurrencyRupeeIcon,
  UsersIcon,
  UserGroupIcon,
  ChartBarIcon,
  TrendingUpIcon,
  TrendingDownIcon
} from '@heroicons/vue/24/outline';

interface Props {
  title: string;
  value: number | string;
  change?: number | string;
  trend?: 'up' | 'down' | 'neutral';
  icon: any;
  color?: 'blue' | 'green' | 'red' | 'yellow' | 'purple' | 'indigo' | 'pink' | 'cyan';
  period?: string;
  showChange?: boolean;
}

const props = defineProps<Props>();

const formattedValue = computed(() => {
  if (typeof props.value === 'number') {
    if (props.title.toLowerCase().includes('revenue') || props.title.toLowerCase().includes('₹')) {
      return `₹${props.value.toLocaleString()}`;
    }
    if (props.title.toLowerCase().includes('leads') || props.title.toLowerCase().includes('customers')) {
      return props.value.toLocaleString();
    }
    return props.value;
  }
  return props.value;
});

const changeClass = computed(() => {
  const change = Number(props.change);
  if (change > 0) return 'text-green-600 dark:text-green-400 font-medium flex items-center gap-1';
  if (change < 0) return 'text-red-600 dark:text-red-400 font-medium flex items-center gap-1';
  return 'text-gray-600 dark:text-gray-400 font-medium flex items-center gap-1';
});

const showChange = computed(() => props.showChange ?? (props.change !== undefined && props.change !== null));

const colorClasses = {
  blue: 'bg-blue-100 dark:bg-blue-900/20 text-blue-600 dark:text-blue-400',
  green: 'bg-green-100 dark:bg-green-900/20 text-green-600 dark:text-green-400',
  red: 'bg-red-100 dark:bg-red-900/20 text-red-600 dark:text-red-400',
  yellow: 'bg-yellow-100 dark:bg-yellow-900/20 text-yellow-600 dark:text-yellow-400',
  purple: 'bg-purple-100 dark:bg-purple-900/20 text-purple-600 dark:text-purple-400',
  indigo: 'bg-indigo-100 dark:bg-indigo-900/20 text-indigo-600 dark:text-indigo-400',
  pink: 'bg-pink-100 dark:bg-pink-900/20 text-pink-600 dark:text-pink-400',
  cyan: 'bg-cyan-100 dark:bg-cyan-900/20 text-cyan-600 dark:text-cyan-400',
};

const iconClass = computed(() => {
  const color = props.color || 'blue';
  return `w-12 h-12 rounded-lg flex items-center justify-center ${colorClasses[color]}`;
});
</script>

<style scoped>
@layer utilities {
  .stats-card {
    @apply bg-white dark:bg-slate-900 rounded-xl p-6 shadow-sm border border-gray-200 dark:border-slate-700;
  }

  .stats-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: linear-gradient(90deg, var(--primary-blue, #002F47), var(--accent-green, #299B40));
  }
}
</style>