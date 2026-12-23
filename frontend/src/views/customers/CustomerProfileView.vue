<template>
  <div class="p-6 lg:p-8">
    <div class="flex items-center justify-between mb-6">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Customer Profile</h1>
        <p class="text-gray-500 dark:text-gray-400">Customer #{{ customer?.id }}</p>
      </div>
      <div>
        <button @click="refresh" class="px-3 py-1.5 border border-gray-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-800 text-sm hover:text-primary-600 focus:ring-2 focus:ring-primary-500 focus:outline-none">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><line x1="4" y1="2" x2="4" y2="10"/><line x1="11" y1="2" x2="11" y2="14"/><line x1="21" y1="2" x2="21" y2="14"/><line x1="16" y1="6" x2="21" y2="6"/></svg>
          Refresh
        </button>
      </div>
    </div>

    <div v-if="!customer" class="p-4 bg-red-50 dark:bg-red-900 rounded-lg text-red-600">
      Customer not found
    </div>

    <div v-if="customer">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
        <!-- Basic Info -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Basic Information</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Name:</span>
              <span class="flex-1 capitalize">{{ customer.name }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Email:</span>
              <span class="flex-1">{{ customer.email }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Company:</span>
              <span class="flex-1 capitalize">{{ customer.company || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Phone:</span>
              <span class="flex-1">{{ customer.phone }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Assigned Technician:</span>
              <span class="flex-1">{{ customer.assigned_technician || 'Unassigned' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Status:</span>
              <span :class="getStatusClass(customer.status)" class="font-medium capitalize">{{ customer.status }}</span>
            </div>
          </div>
        </div>

        <!-- Contact & Location -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Contact & Location</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Address:</span>
              <span class="flex-1">{{ customer.address || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">City:</span>
              <span class="flex-1">{{ customer.city || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">State:</span>
              <span class="flex-1">{{ customer.state || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Pincode:</span>
              <span class="flex-1">{{ customer.pincode || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">GST Number:</span>
              <span class="flex-1">{{ customer.gst_number || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Source:</span>
              <span class="flex-1 capitalize">{{ customer.source }}</span>
            </div>
          </div>
        </div>

        <!-- CRM Metadata -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">CRM Information</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Assigned By:</span>
              <span class="flex-1">{{ customer.assigned_by || 'System' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Created At:</span>
              <span class="flex-1">{{ customer.created_at ? new Date(customer.created_at).toLocaleDateString() : 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Last Contact:</span>
              <span class="flex-1">{{ customer.last_contact ? new Date(customer.last_contact).toLocaleDateString() : 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Total Invoices:</span>
              <span class="flex-1">{{ customer.total_invoices || 0 }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Total Spent:</span>
              <span class="flex-1 text-primary">₹{{ (customer.total_spent || 0).toLocaleString() }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Activity Timeline -->
      <div class="card">
        <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Activity Timeline</h2>
        <div class="space-y-3" v-if="customer.activity_log && customer.activity_log.length > 0">
          <div v-for="activity in customer.activity_log" :key="activity.id" class="text-xs text-gray-500 dark:text-gray-400">
            <span class="font-medium text-gray-600 dark:text-gray-300">{{ activity.timestamp }}</span>
            <span>{{ activity.text }}</span>
          </div>
        </div>
        <p v-else class="text-sm text-gray-500 dark:text-gray-400 p-4 bg-gray-50 dark:bg-slate-800 rounded-lg">No activity logged</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import { useCustomerStore } from '@/stores/customers';

const router = useRouter();
const route = useRoute();
const customerStore = useCustomerStore();

const customerId = route.params.id;
const customer = ref<any>(null);

const loadCustomer = async () => {
  if (customerId) {
    const data = await customerStore.getCustomer(customerId);
    customer.value = data;
  }
};

watch(() => customerId, () => {
  loadCustomer();
});

loadCustomer();

const getStatusClass = (status: string) => {
  const classes: Record<string, string> = {
    'Active': 'text-primary-600 dark:text-primary-400',
    'Inactive': 'text-gray-500 dark:text-gray-400',
    'Lead': 'text-warning-600 dark:text-warning-400',
    'Prospect': 'text-yellow-600 dark:text-yellow-400',
    'Customer': 'text-green-600 dark:text-green-400',
  };
  return classes[status] || 'text-gray-500 dark:text-gray-400';
};
</script>

<style scoped>
.text-primary-600 { color: #2563eb; }
.text-warning-600 { color: #d97706; }
.text-yellow-600 { color: #ca8a04; }
.text-green-600 { color: #10b981; }
.card {
  @apply bg-white dark:bg-slate-800 rounded-lg p-4 border border-gray-200 dark:border-slate-700;
}
</style>