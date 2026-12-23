<template>
  <div class="p-6 lg:p-8">
    <div class="flex items-center justify-between mb-6">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Invoice Detail</h1>
        <p class="text-gray-500 dark:text-gray-400">Invoice #{{ invoice?.invoice_number }}</p>
      </div>
      <div>
        <button @click="refresh" class="px-3 py-1.5 border border-gray-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-800 text-sm hover:text-primary-600 focus:ring-2 focus:ring-primary-500 focus:outline-none">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><line x1="4" y1="2" x2="4" y2="10"/><line x1="11" y1="2" x2="11" y2="14"/><line x1="21" y1="2" x2="21" y2="14"/><line x1="16" y1="6" x2="21" y2="6"/></svg>
          Refresh
        </button>
      </div>
    </div>

    <div v-if="!invoice" class="p-4 bg-red-50 dark:bg-red-900 rounded-lg text-red-600">
      Invoice not found
    </div>

    <div v-if="invoice">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
        <!-- Invoice Info -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Invoice Information</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Invoice Number:</span>
              <span class="flex-1 capitalize">{{ invoice.invoice_number }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Customer:</span>
              <span class="flex-1 capitalize">{{ invoice.customer_name || 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Status:</span>
              <span :class="getStatusClass(invoice.status)" class="font-medium capitalize">{{ invoice.status }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Issue Date:</span>
              <span class="flex-1">{{ invoice.issue_date ? new Date(invoice.issue_date).toLocaleDateString() : 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Due Date:</span>
              <span class="flex-1">{{ invoice.due_date ? new Date(invoice.due_date).toLocaleDateString() : 'N/A' }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Payment Method:</span>
              <span class="flex-1">{{ invoice.payment_method || 'Not specified' }}</span>
            </div>
          </div>
        </div>

        <!-- Pricing -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Pricing</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Invoice Amount:</span>
              <span class="flex-1 text-primary">₹{{ invoice.amount.toLocaleString() }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Paid Amount:</span>
              <span class="flex-1 text-success">₹{{ (invoice.paid_amount || 0).toLocaleString() }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Remaining:</span>
              <span class="flex-1 {{ invoice.remaining_amount < invoice.amount ? 'text-primary' : 'text-error' }}">
                ₹{{ (invoice.remaining_amount || invoice.amount).toLocaleString() }}
              </span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400 border-t border-gray-200 dark:border-slate-700 pt-4">
              <span class="w-12 inline-block">Discount (%):</span>
              <span class="flex-1">{{ invoice.discount_percentage || 0 }}%</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Tax (%):</span>
              <span class="flex-1">{{ invoice.tax_percentage || 0 }}%</span>
            </div>
          </div>
        </div>

        <!-- Payment Status -->
        <div class="card">
          <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-3">Payment Status</h2>
          <div class="space-y-3">
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Paid %:</span>
              <span class="flex-1">{{ invoice.total_paid_percentage || 0 }}%</span>
            </div>
            <div v-if="invoice.payment_date" class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Paid On:</span>
              <span class="flex-1">{{ new Date(invoice.payment_date).toLocaleDateString() }}</span>
            </div>
            <div class="flex text-sm text-gray-500 dark:text-gray-400">
              <span class="w-12 inline-block">Next Payment:</span>
              <span class="flex-1">{{ invoice.next_payment_date ? new Date(invoice.next_payment_date).toLocaleDateString() : 'N/A' }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Line Items -->
      <div v-if="invoice.line_items && invoice.line_items.length > 0" class="mt-8">
        <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Line Items</h2>
        <div class="overflow-x-auto">
          <table class="w-full rounded-lg shadow-sm">
            <thead>
              <tr class="border-b border-gray-200 dark:border-slate-700">
                <th class="text-left text-xs font-medium text-gray-500 dark:text-gray-400 py-3 px-4">Description</th>
                <th class="text-left text-xs font-medium text-gray-500 dark:text-gray-400 py-3 px-4">Quantity</th>
                <th class="text-left text-xs font-medium text-gray-500 dark:text-gray-400 py-3 px-4">Rate</th>
                <th class="text-left text-xs font-medium text-gray-500 dark:text-gray-400 py-3 px-4">Amount</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(item, index) in invoice.line_items" :key="index">
                <td class="text-sm text-gray-500 dark:text-gray-400 py-4 px-4 capitalize">{{ item.description }}</td>
                <td class="text-sm text-gray-500 dark:text-gray-400 py-4 px-4">{{ item.quantity }}</td>
                <td class="text-sm text-gray-500 dark:text-gray-400 py-4 px-4">₹{{ item.rate.toLocaleString() }}</td>
                <td class="text-sm text-gray-500 dark:text-gray-400 py-4 px-4">₹{{ (item.quantity * item.rate).toLocaleString() }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import { useInvoiceStore } from '@/stores/invoices';

const router = useRouter();
const route = useRoute();
const invoiceStore = useInvoiceStore();

const invoiceId = route.params.id;
const invoice = ref<any>(null);

const loadInvoice = async () => {
  if (invoiceId) {
    const data = await invoiceStore.getInvoice(invoiceId);
    invoice.value = data;
  }
};

watch(() => invoiceId, () => {
  loadInvoice();
});

loadInvoice();

const getStatusClass = (status: string) => {
  const classes: Record<string, string> = {
    'Paid': 'text-success-600 dark:text-success-400',
    'Pending': 'text-warning-600 dark:text-warning-400',
    'Overdue': 'text-error-600 dark:text-error-400',
    'Partially Paid': 'text-primary-600 dark:text-primary-400',
    'Cancelled': 'text-gray-500 dark:text-gray-400',
  };
  return classes[status] || 'text-gray-500 dark:text-gray-400';
};
</script>

<style scoped>
.text-primary-600 { color: #2563eb; }
.text-success-600 { color: #10b981; }
.text-error-600 { color: #ef4444; }
.card {
  @apply bg-white dark:bg-slate-800 rounded-lg p-4 border border-gray-200 dark:border-slate-700;
}
</style>