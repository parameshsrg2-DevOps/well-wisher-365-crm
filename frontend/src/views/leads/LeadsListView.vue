<template>
  <div class="p-4 lg:p-6">
    <div class="flex justify-between items-center mb-6">
      <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Leads Management</h1>
      <div class="flex gap-2">
        <router-link to="/leads/new" class="btn btn-primary">
          <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path>
          </svg>
          New Lead
        </router-link>
        <select v-model="statusFilter" class="px-3 py-1.5 border border-gray-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-800 text-sm focus:ring-2 focus:ring-primary-500">
          <option value="">All Statuses</option>
          <option value="new">New</option>
          <option value="contacted">Contacted</option>
          <option value="qualified">Qualified</option>
          <option value="quoted">Quoted</option>
          <option value="won">Converted</option>
          <option value="lost">Lost</option>
        </select>
      </div>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
      <div v-for="status in leadStatuses" :key="status" class="p-3 rounded-lg text-center bg-white dark:bg-slate-900 border border-gray-200 dark:border-slate-700">
        <div class="text-3xl font-bold text-primary" :style="`color: ${getStatusColor(status)}`">{{ getStatusCount(status) }}</div>
        <div class="mt-1 text-xs text-gray-500 dark:text-gray-400 capitalize">{{ status | titlecase }}</div>
      </div>
    </div>

    <div class="mt-6 overflow-x-auto">
      <table class="min-w-full bg-white dark:bg-slate-900 rounded-xl overflow-hidden">
        <thead>
          <tr class="border-b border-gray-200 dark:border-slate-700">
            <th class="p-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Lead ID</th>
            <th class="p-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Source</th>
            <th class="p-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Customer</th>
            <th class="p-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Property</th>
            <th class="p-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Service</th>
            <th class="p-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Area</th>
            <th class="p-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Status</th>
            <th class="p-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Created</th>
            <th class="p-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="lead in filteredLeads" :key="lead.id" class="border-b border-gray-200 dark:border-slate-700 hover:bg-gray-50 dark:hover:bg-slate-800">
            <td class="p-3 font-mono text-xs text-gray-600 dark:text-gray-300">{{ lead.id.substring(0, 8) }}...</td>
            <td class="p-3 text-xs text-primary capitalize">{{ lead.source | sourceToLabel }}</td>
            <td class="p-3 text-xs text-gray-600 dark:text-gray-300">{{ lead.customer_name || 'Unassigned' }}</td>
            <td class="p-3 text-xs text-gray-600 dark:text-gray-300">{{ lead.property_type || 'N/A' }}</td>
            <td class="p-3 text-xs text-gray-600 dark:text-gray-300">{{ lead.service_interests?.[0]?.name || 'N/A' }}</td>
            <td class="p-3 text-xs text-gray-600 dark:text-gray-300">{{ lead.area || 'N/A' }}</td>
            <td class="p-3 text-xs font-medium text-gray-600 dark:text-gray-300" :class="getStatusBadgeClass(lead.status)">
              {{ lead.status | titlecase }}
            </td>
            <td class="p-3 text-xs text-gray-500 dark:text-gray-400">{{ formatDate(lead.created_at) }}</td>
            <td class="p-3 text-right">
              <div class="flex gap-1">
                <router-link :to="'/leads/' + lead.id" class="text-xs text-primary hover:underline">View</router-link>
                <button @click="deleteLead(lead.id)" class="text-xs text-red-500 hover:underline">Delete</button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';
import { useLeadStore } from '@/stores/leads';
import { Badge } from '@/components/ui/Badge';

const leadStore = useLeadStore();

// Filters
const statusFilter = ref('');

// Computed
const filteredLeads = computed(() => {
  return leadStore.leads.value.filter(lead =>
    !statusFilter.value || lead.status === statusFilter.value
  );
});

const leadStatuses = computed(() => [
  { status: 'new', count: leadStore.getLeadCountByStatus('new'), color: 'blue' },
  { status: 'contacted', count: leadStore.getLeadCountByStatus('contacted'), color: 'yellow' },
  { status: 'qualified', count: leadStore.getLeadCountByStatus('qualified'), color: 'green' },
  { status: 'quoted', count: leadStore.getLeadCountByStatus('quoted'), color: 'purple' },
  { status: 'won', count: leadStore.getLeadCountByStatus('won'), color: 'green' },
  { status: 'lost', count: leadStore.getLeadCountByStatus('lost'), color: 'red' },
]);

const getStatusCount = (status: string) => {
  return leadStore.getLeadCountByStatus(status);
};

const getStatusColor = (status: string) => {
  const colors: Record<string, string> = {
    new: 'bg-blue-100 dark:bg-blue-900/20 text-blue-600 dark:text-blue-400',
    contacted: 'bg-yellow-100 dark:bg-yellow-900/20 text-yellow-600 dark:text-yellow-400',
    qualified: 'bg-green-100 dark:bg-green-900/20 text-green-600 dark:text-green-400',
    quoted: 'bg-purple-100 dark:bg-purple-900/20 text-purple-600 dark:text-purple-400',
    won: 'bg-emerald-100 dark:bg-emerald-900/20 text-emerald-600 dark:text-emerald-400',
    lost: 'bg-red-100 dark:bg-red-900/20 text-red-600 dark:text-red-400',
  };
  return colors[status] || 'text-gray-500';
};

const deleteLead = async (id: string) => {
  await leadStore.deleteLead(id);
  leadStore.fetchLeads();
};
</script>

<style scoped>
.text-primary-600 {
  color: #2563eb;
}
</style>