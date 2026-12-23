<template>
  <div class="p-6 lg:p-8">
    <div class="flex items-center justify-between mb-6">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Quote Detail</h1>
        <p class="text-gray-500 dark:text-gray-400">Quote #{{ quote?.quote_number }}</p>
      </div>
      <div>
        <button @click="refresh" class="px-3 py-1.5 border border-gray-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-800 text-sm hover:text-primary-600 focus:ring-2 focus:ring-primary-500 focus:outline-none">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><line x1="4" y1="2" x2="4" y2="10"/><line x1="11" y1="2" x2="11" y2="14"/><line x1="21" y1="2" x2="21" y2="14"/><line x1="16" y1="6" x2="21" y2="6"/></svg>
          Refresh
        </button>
      </div>
    </div>

    <div v-if="!quote" class="p-4 bg-red-50 dark:bg-red-900 rounded-lg text-red-600">
      Quote not found
    </div>

    <div v-if="quote">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
        <!-- Quote Info -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Quote Information</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Quote Number:</span>
              <span class="flex-1 capitalize">{{ quote.quote_number }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Customer:</span>
              <span class="flex-1 capitalize">{{ quote.customer_name || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Status:</span>
              <span :class="getStatusClass(quote.status)" class="font-medium capitalize">{{ quote.status }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Created At:</span>
              <span class="flex-1">{{ quote.created_at ? new Date(quote.created_at).toLocaleDateString() : 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Valid Until:</span>
              <span class="flex-1">{{ quote.valid_until ? new Date(quote.valid_until).toLocaleDateString() : 'N/A' }}</span>
            </div>
          </div>
        </div>

        <!-- Pricing -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Pricing</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Base Amount:</span>
              <span class="flex-1 text-primary">₹{{ quote.base_amount.toLocaleString() }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Tax (%):</span>
              <span class="flex-1">{{ quote.tax_percentage || 0 }}%</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Discount (%):</span>
              <span class="flex-1">{{ quote.discount_percentage || 0 }}%</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Total Amount:</span>
              <span class="flex-1 text-success font-medium">₹{{ quote.total_amount.toLocaleString() }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400 border-t border-gray-200 dark:border-slate-700 pt-4">
              <span class="w-12 inline-block">Paid Amount:</span>
              <span class="flex-1 text-gray-500 dark:text-gray-400">₹{{ (quote.paid_amount || 0).toLocaleString() }}</span>
            </div>
          </div>
        </div>

        <!-- Services Included -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Services Included</h2>
          <div v-if="quote.services && quote.services.length > 0" class="space-y-2">
            <span v-for="service in quote.services" :key="service.id" class="px-2 py-1 text-xs rounded bg-primary-50 dark:bg-primary-900/20 text-primary-600 dark:text-primary-400 capitalize">
              {{ service.name }}
            </span>
          </div>
          <p v-else class="text-sm text-gray-500 dark:text-gray-400 p-4 bg-gray-50 dark:bg-slate-800 rounded-lg">No services included</p>
        </div>
      </div>

      <!-- Notes & Terms -->
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Notes</h2>
          <div class="space-y-3" v-if="quote.notes && quote.notes.length > 0">
            <div v-for="note in quote.notes" :key="note.id" class="text-xs text-gray-500 dark:text-gray-400">
              <span class="font-medium text-gray-600 dark:text-gray-300">{{ note.timestamp }}</span>
              <span>{{ note.text }}</span>
            </div>
          </div>
          <p v-else class="text-sm text-gray-500 dark:text-gray-400 p-4 bg-gray-50 dark:bg-slate-800 rounded-lg">No notes</p>
        </div>

        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Terms & Conditions</h2>
          <p class="text-sm text-gray-500 dark:text-gray-400 line-clamp-4" v-if="quote.terms_and_conditions">{{ quote.terms_and_conditions }}</p>
          <p v-else class="text-sm text-gray-500 dark:text-gray-400 p-4 bg-gray-50 dark:bg-slate-800 rounded-lg">No terms specified</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import { useQuoteStore } from '@/stores/quotes';

const router = useRouter();
const route = useRoute();
const quoteStore = useQuoteStore();

const quoteId = route.params.id;
const quote = ref<any>(null);

const loadQuote = async () => {
  if (quoteId) {
    const data = await quoteStore.getQuote(quoteId);
    quote.value = data;
  }
};

watch(() => quoteId, () => {
  loadQuote();
});

loadQuote();

const getStatusClass = (status: string) => {
  const classes: Record<string, string> = {
    'Pending': 'text-warning-600 dark:text-warning-400',
    'Accepted': 'text-success-600 dark:text-success-400',
    'Rejected': 'text-error-600 dark:text-error-400',
    'Expired': 'text-gray-500 dark:text-gray-400',
    'Converted': 'text-primary-600 dark:text-primary-400',
  };
  return classes[status] || 'text-gray-500 dark:text-gray-400';
};
</script>

<style scoped>
.text-primary-600 { color: #2563eb; }
.text-success-600 { color: #10b981; }
.text-warning-600 { color: #d97706; }
.text-error-600 { color: #ef4444; }
.card {
  @apply bg-white dark:bg-slate-800 rounded-lg p-4 border border-gray-200 dark:border-slate-700;
}
</style>