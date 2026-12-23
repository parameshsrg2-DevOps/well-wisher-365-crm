<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Invoices</h1>
        <p class="text-gray-500 dark:text-gray-400">
          Manage invoices and payments.
        </p>
      </div>

      <div class="flex items-center gap-3">
        <button
          @click="navigateTo('/invoices/new')"
          class="inline-flex items-center gap-2 rounded-md bg-primary-600 px-4 py-2 text-sm font-medium text-white shadow-sm hover:bg-primary-700 dark:bg-primary-500 dark:text-primary-100 dark:hover:bg-primary-400 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-2"
        >
          <svg class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
          </svg>
          New Invoice
        </button>
      </div>
    </div>

    <!-- Search and Filters -->
    <div class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-4">
      <div class="grid grid-cols-1 gap-4 sm:grid-cols-4 md:grid-cols-5">
        <div>
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300 block mb-1">Search</label>
          <input
            v-model="search"
            type="text"
            placeholder="Invoice number or customer name"
            class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
            @focus="searchFocus = true"
            @blur="searchFocus = false"
          />
        </div>

        <div>
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300 block mb-1">Status</label>
          <select
            v-model="filterStatus"
            class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
          >
            <option value="">All Statuses</option>
            <option value="draft">Draft</option>
            <option value="sent">Sent</option>
            <option value="paid">Paid</option>
            <option value="partial">Partial</option>
            <option value="overdue">Overdue</option>
            <option value="cancelled">Cancelled</option>
          </select>
        </div>

        <div>
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300 block mb-1">Customer</label>
          <select
            v-model="filterCustomer"
            class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
          >
            <option value="">All Customers</option>
            <option v-for="customer in availableCustomers" :key="customer.id" :value="customer.id">
              {{ customer.name.fullName || customer.company_name }}
            </option>
            <option value="none">None</option>
          </select>
        </div>

        <div>
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300 block mb-1">Payment Method</label>
          <select
            v-model="filterPaymentMethod"
            class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
          >
            <option value="">All Methods</option>
            <option value="cash">Cash</option>
            <option value="card">Card</option>
            <option value="bank-transfer">Bank Transfer</option>
            <option value="online">Online</option>
          </select>
        </div>
      </div>
    </div>

    <!-- Invoices Table -->
    <div v-if="loading" class="py-12 text-center">
      <div class="animate-spin h-8 w-8 mx-auto border-4 border-gray-200 border-t-primary-600 rounded-full"></div>
      <p class="mt-4 text-gray-500 dark:text-gray-400">Loading invoices...</p>
    </div>

    <div v-else class="overflow-x-auto">
      <table class="min-w-full divide-y divide-gray-200 dark:divide-slate-700">
        <thead class="bg-gray-50 dark:bg-slate-800">
          <tr>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">#</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Invoice #</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Customer</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Amount</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Paid</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Status</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Due Date</th>
            <th scope="col" class="relative px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Actions</th>
          </tr>
        </thead>
        <tbody class="bg-white dark:bg-slate-800">
          <tr v-for="invoice in filteredInvoices" :key="invoice.id" class="hover:bg-gray-50 dark:hover:bg-slate-700">
            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900 dark:text-white">
              {{ invoice.id }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              <span class="font-medium text-gray-900 dark:text-white">{{ invoice.invoice_number }}</span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ invoice.customer_name || 'Unassigned' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              ${{ invoice.total_amount || 0 }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              ${{ invoice.amount_paid || 0 }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap">
              <span
                :class="['px-2', 'py-1', roundedClass, 'text-xs font-medium', statusInvoiceClass]"
              >
                {{ invoice.status_display }}
              </span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ new Date(invoice.due_date).toLocaleDateString() }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
              <div class="flex gap-2">
                <button
                  @click="viewInvoice(invoice.id)"
                  class="text-primary-600 hover:text-primary-700 dark:text-primary-400 dark:hover:text-primary-300 underline"
                >
                  View
                </button>
                <button
                  @click="recordPayment(invoice.id)"
                  class="text-yellow-600 hover:text-yellow-700 dark:text-yellow-500 dark:hover:text-yellow-400 underline"
                >
                  Record Payment
                </button>
              </div>
            </td>
          </tr>
          <tr v-if="filteredInvoices.length === 0">
            <td colspan="7" class="px-6 py-12 text-center text-gray-500 dark:text-gray-400">
              No invoices found
            </td>
          </tr>
        </tbody>
      </table>

      <!-- Pagination -->
      <div class="flex items-center justify-between px-6 py-4">
        <p class="text-sm text-gray-500 dark:text-gray-400">
          Showing {{ pagination.start }}–{{ pagination.end }} of {{ pagination.total }} invoices
        </p>

        <div class="flex items-center gap-2">
          <select
            v-model="pagination.pageSize"
            class="rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
          >
            <option value="10">10</option>
            <option value="20">20</option>
            <option value="50">50</option>
            <option value="100">100</option>
          </select>

          <div class="flex gap-2">
            <button
              @click="prevPage"
              :disabled="pagination.page <= 1"
              class="inline-flex items-center rounded-md bg-white px-3 py-1.5 text-sm font-medium text-gray-500 shadow-sm hover:bg-gray-50 dark:bg-slate-800 dark:text-gray-300 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-2"
            >
              <svg v-if="pagination.page > 1" class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
              </svg>
              <svg v-else class="h-4 w-4 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
              </svg>
            </button>

            <span class="mx-2 text-sm text-gray-500 dark:text-gray-400">/{{ pagination.totalPages }}</span>

            <button
              @click="nextPage"
              :disabled="pagination.page >= pagination.totalPages"
              class="inline-flex items-center rounded-md bg-white px-3 py-1.5 text-sm font-medium text-gray-500 shadow-sm hover:bg-gray-50 dark:bg-slate-800 dark:text-gray-300 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-2"
            >
              <svg v-if="pagination.page < pagination.totalPages" class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7m-7-7l7 7" />
              </svg>
              <svg v-else class="h-4 w-4 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7m-7-7l7 7" />
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from '@/stores'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()
const store = useStore()

// State
const search = ref('')
const filterStatus = ref<string | null>(null)
const filterCustomer = ref<string | null>(null)
const filterPaymentMethod = ref<string | null>(null)
const loading = ref(true)

// Computed properties for status classes
const statusInvoiceClass = computed(() => {
  const status = filteredInvoices.value?.[0]?.status || 'draft'
  const mapping: Record<string, string> = {
    draft: 'bg-gray-100 text-gray-600 dark:bg-slate-700 dark:text-gray-300',
    sent: 'bg-primary-100 text-primary-600 dark:bg-primary-900 dark:text-primary-300',
    paid: 'bg-green-100 text-green-600 dark:bg-green-900 dark:text-green-300',
    partial: 'bg-blue-100 text-blue-600 dark:bg-blue-900 dark:text-blue-300',
    overdue: 'bg-orange-100 text-orange-600 dark:bg-orange-900 dark:text-orange-300',
    cancelled: 'bg-red-100 text-red-600 dark:bg-red-900 dark:text-red-300',
  }
  return mapping[status] || mapping.draft
})

const roundedClass = computed(() => 'rounded')

const availableCustomers = computed(() => {
  return store.customers.items.slice(0, 20).map((c: any) => ({
    id: c.id,
    name: { fullName: c.name.fullName, company_name: c.company_name }
  }))
})

// Get computed filtered invoices from the store
const filteredInvoices = computed(() => {
  const allInvoices = store.invoices.items
  let results = [...allInvoices]

  // Filter by search
  if (search.value) {
    const term = search.value.toLowerCase()
    results = results.filter(
      (i) =>
        i.invoice_number.toLowerCase().includes(term) ||
        (i.customer_name && i.customer_name.toLowerCase().includes(term))
    )
  }

  // Filter by status
  if (filterStatus.value) {
    results = results.filter((i) => i.status === filterStatus.value)
  }

  // Filter by customer
  if (filterCustomer.value) {
    results = results.filter((i) => i.customer_id === filterCustomer.value)
  }

  // Filter by payment method
  if (filterPaymentMethod.value) {
    results = results.filter((i) => i.payment_method === filterPaymentMethod.value)
  }

  // Apply pagination
  const start = (pagination.value.page - 1) * pagination.value.pageSize
  const end = start + pagination.value.pageSize
  results = results.slice(start, end)

  return results
})

// Methods
const fetchInvoices = async () => {
  loading.value = true
  try {
    const data = await store.fetchInvoices({
      search: search.value,
      status: filterStatus.value,
      customer_id: filterCustomer.value,
      payment_method: filterPaymentMethod.value,
      page: pagination.value.page,
      page_size: pagination.value.pageSize,
    })
    pagination.value = data.pagination
    store.setInvoices(data.invoices)
  } catch (error) {
    console.error('Failed to fetch invoices:', error)
  } finally {
    loading.value = false
  }
}

const prevPage = () => {
  if (pagination.value.page > 1) {
    pagination.value.page--
    fetchInvoices()
  }
}

const nextPage = () => {
  if (pagination.value.page < pagination.value.totalPages) {
    pagination.value.page++
    fetchInvoices()
  }
}

const navigateTo = (path: string) => {
  router.push(path)
}

const viewInvoice = (id: string) => {
  router.push(`/invoices/${id}`)
}

const recordPayment = (id: string) => {
  router.push(`/invoices/${id}/payment`)
}

// Lifecycle
onMounted(() => {
  fetchInvoices()
})
</script>

<style scoped>
</style>