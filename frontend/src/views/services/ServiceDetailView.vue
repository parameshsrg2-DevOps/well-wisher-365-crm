<template>
  <div class="p-6 lg:p-8">
    <div class="flex items-center justify-between mb-6">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Service Detail</h1>
        <p class="text-gray-500 dark:text-gray-400">Service #{{ service?.id }}</p>
      </div>
      <div>
        <button @click="refresh" class="px-3 py-1.5 border border-gray-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-800 text-sm hover:text-primary-600 focus:ring-2 focus:ring-primary-500 focus:outline-none">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><line x1="4" y1="2" x2="4" y2="10"/><line x1="11" y1="2" x2="11" y2="14"/><line x1="21" y1="2" x2="21" y2="14"/><line x1="16" y1="6" x2="21" y2="6"/></svg>
          Refresh
        </button>
      </div>
    </div>

    <div v-if="!service" class="p-4 bg-red-50 dark:bg-red-900 rounded-lg text-red-600">
      Service not found
    </div>

    <div v-if="service">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
        <!-- Service Info -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Service Information</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Title:</span>
              <span class="flex-1 capitalize">{{ service.title }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Customer:</span>
              <span class="flex-1 capitalize">{{ service.customer_name || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Technician:</span>
              <span class="flex-1">{{ service.technician_name || 'Unassigned' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Status:</span>
              <span :class="getStatusClass(service.status)" class="font-medium capitalize">{{ service.status }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Category:</span>
              <span class="flex-1 capitalize">{{ service.category || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Estimated Duration:</span>
              <span class="flex-1">{{ service.estimated_duration || 'N/A' }} mins</span>
            </div>
          </div>
        </div>

        <!-- Pricing -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Pricing</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Base Price:</span>
              <span class="flex-1 text-primary">₹{{ service.base_price.toLocaleString() }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Tax (%):</span>
              <span class="flex-1">{{ service.tax_percentage || 0 }}%</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Discount (%):</span>
              <span class="flex-1">{{ service.discount_percentage || 0 }}%</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Final Price:</span>
              <span class="flex-1 text-success font-medium">₹{{ (service.final_price || service.base_price).toLocaleString() }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400 border-t border-gray-200 dark:border-slate-700 pt-4">
              <span class="w-12 inline-block">Total:</span>
              <span class="flex-1 text-success font-medium">₹{{ (service.total_price || service.base_price).toLocaleString() }}</span>
            </div>
          </div>
        </div>

        <!-- Service Details -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Service Details</h2>
          <div class="space-y-3">
            <div v-if="service.description" class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Description:</span>
              <span class="flex-1 capitalize">{{ service.description }}</span>
            </div>
            <div v-if="service.special_instructions" class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Special Instructions:</span>
              <span class="flex-1 capitalize">{{ service.special_instructions }}</span>
            </div>
            <div v-if="service.service_date" class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Service Date:</span>
              <span class="flex-1">{{ new Date(service.service_date).toLocaleDateString() }}</span>
            </div>
            <div v-if="service.location" class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Location:</span>
              <span class="flex-1">{{ service.location }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- History & Notes -->
      <div class="card">
        <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Service History</h2>
        <div class="space-y-3" v-if="service.history && service.history.length > 0">
          <div v-for="entry in service.history" :key="entry.id" class="text-xs text-gray-500 dark:text-gray-400">
            <span class="font-medium text-gray-600 dark:text-gray-300">{{ entry.timestamp }}</span>
            <span>{{ entry.action }}: {{ entry.details }}</span>
          </div>
        </div>
        <p v-else class="text-sm text-gray-500 dark:text-gray-400 p-4 bg-gray-50 dark:bg-slate-800 rounded-lg">No history logged</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import { useServiceStore } from '@/stores/services';

const router = useRouter();
const route = useRoute();
const serviceStore = useServiceStore();

const serviceId = route.params.id;
const service = ref<any>(null);

const loadService = async () => {
  if (serviceId) {
    const data = await serviceStore.getService(serviceId);
    service.value = data;
  }
};

watch(() => serviceId, () => {
  loadService();
});

loadService();

const getStatusClass = (status: string) => {
  const classes: Record<string, string> = {
    'Active': 'text-primary-600 dark:text-primary-400',
    'Completed': 'text-success-600 dark:text-success-400',
    'Pending': 'text-warning-600 dark:text-warning-400',
    'Cancelled': 'text-error-600 dark:text-error-400',
    'Scheduled': 'text-blue-600 dark:text-blue-400',
  };
  return classes[status] || 'text-gray-500 dark:text-gray-400';
};
</script>

<style scoped>
.text-primary-600 { color: #2563eb; }
.text-success-600 { color: #10b981; }
.text-warning-600 { color: #d97706; }
.text-error-600 { color: #ef4444; }
.text-blue-600 { color: #3b82f6; }
.card {
  @apply bg-white dark:bg-slate-800 rounded-lg p-4 border border-gray-200 dark:border-slate-700;
}
</style>