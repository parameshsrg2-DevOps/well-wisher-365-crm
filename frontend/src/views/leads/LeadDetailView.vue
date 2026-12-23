<template>
  <div class="p-6 lg:p-8">
    <div class="flex items-center justify-between mb-6">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Lead Detail</h1>
        <p class="text-gray-500 dark:text-gray-400">Lead #{{ lead?.id }}</p>
      </div>
      <div>
        <select v-model="status" class="px-3 py-1.5 border border-gray-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-800 text-sm focus:ring-2 focus:ring-primary-500">
          <option value="new">New</option>
          <option value="contacted">Contacted</option>
          <option value="qualified">Qualified</option>
          <option value="quoted">Quoted</option>
          <option value="won">Converted</option>
          <option value="lost">Lost</option>
        </select>
        <button @click="updateStatus" class="ml-2 btn btn-success text-sm">Update Status</button>
      </div>
    </div>

    <div v-if="!lead" class="p-4 bg-red-50 dark:bg-red-900 rounded-lg text-red-600">
      Lead not found
    </div>

    <div v-if="lead">
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
        <!-- Lead Info -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Lead Information</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Source:</span>
              <span class="flex-1 capitalize">{{ lead.source | sourceToLabel }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Property:</span>
              <span class="flex-1 capitalize">{{ lead.property_type || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Area:</span>
              <span class="flex-1">{{ lead.area || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Phone:</span>
              <span class="flex-1">{{ lead.phone || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Email:</span>
              <span class="flex-1">{{ lead.email || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Preferred Time:</span>
              <span class="flex-1">{{ lead.preferred_timeframe || 'N/A' }}</span>
            </div>
          </div>
        </div>

        <!-- Customer Info -->
        <div v-if="lead.customer" class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Customer</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Name:</span>
              <span class="flex-1 capitalize">{{ lead.customer_name }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Phone:</span>
              <span class="flex-1">{{ lead.customer_phone }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Email:</span>
              <span class="flex-1">{{ lead.customer_email }}</span>
            </div>
          </div>
        </div>

        <!-- Service Interests -->
        <div v-if="lead.service_interests?.length" class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Service Interests</h2>
          <div class="flex flex-wrap gap-2">
            <span v-for="service in lead.service_interests" :key="service.id" class="px-2 py-1 text-xs rounded bg-primary-50 dark:bg-primary-900/20 text-primary-600 dark:text-primary-400 capitalize">
              {{ service.name }}
            </span>
          </div>
        </div>

        <!-- Budget -->
        <div v-if="lead.budget_min" class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Budget</h2>
          <div class="flex text-sm text-gray-500 dark:text-gray-400">
            <span class="w-12 inline-block">Min:</span>
            <span class="flex-1 text-primary">₹{{ lead.budget_min.toLocaleString() }}</span>
          </div>
          <div class="flex text-sm text-gray-500 dark:text-gray-400">
            <span class="w-12 inline-block">Max:</span>
            <span class="flex-1 text-primary">₹{{ lead.budget_max.toLocaleString() }}</span>
          </div>
        </div>

        <!-- Notes -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Notes & Activity</h2>
          <div class="space-y-3">
            <textarea v-model="newNote" rows="2" class="w-full px-3 py-2 border border-gray-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-800 text-sm focus:ring-2 focus:ring-primary-500" placeholder="Add a note..." />
            <button @click="addNote" class="mt-2 btn btn-primary text-sm">Add Note</button>
          </div>
          <div v-for="note in lead.notes" :key="note.id" class="text-xs text-gray-500 dark:text-gray-400">
            <span class="font-medium text-gray-600 dark:text-gray-300">{{ note.timestamp }}</span>
            <span>{{ note.text }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue';
import { useLeadStore } from '@/stores/leads';
import { Badge } from '@/components/ui/Badge';

const leadStore = useLeadStore();
const router = useRouter();

const props = defineProps<{ id: string }>();
const route = useRoute();

const status = ref<string>('new');
const newNote = ref<string>('');

const loadLead = async () => {
  const id = route.params.id || props.id;
  if (id) {
    const lead = await leadStore.getLead(id);
    // Transform lead data for display
    // Note: This is a simplified view - in production, use proper Vue Router binding
    leadStore.fetchLeads();
  }
};

loadLead();

// Transform source
const sourceToLabel = (value: string) => {
  const map: Record<string, string> = {
    website: 'Website',
    whatsapp: 'WhatsApp',
    call: 'Phone Call',
    referral: 'Referral',
    'pest-buddy': 'Pest Buddy',
    'pricing-calculator': 'Pricing Calculator',
  };
  return map[value] || value;
};
</script>

<style scoped>
.text-primary-600 { color: #2563eb; }
</style>