<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Customers</h1>
        <p class="text-gray-500 dark:text-gray-400">
          Manage your customer accounts and contacts.
        </p>
      </div>

      <div class="flex items-center gap-3">
        <button
          @click="navigateTo('/customers/new')"
          class="inline-flex items-center gap-2 rounded-md bg-primary-600 px-4 py-2 text-sm font-medium text-white shadow-sm hover:bg-primary-700 dark:bg-primary-500 dark:text-primary-100 dark:hover:bg-primary-400 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-2"
        >
          <svg class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
          </svg>
          New Customer
        </button>
      </div>
    </div>

    <!-- Search and Filters -->
    <div class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-4">
      <div class="grid grid-cols-1 gap-4 sm:grid-cols-3 md:grid-cols-5">
        <div>
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300 block mb-1">Search</label>
          <input
            v-model="search"
            type="text"
            placeholder="Name, email, or company"
            class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
          />
        </div>

        <div>
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300 block mb-1">Status</label>
          <select
            v-model="filterStatus"
            class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
          >
            <option value="">All Statuses</option>
            <option value="active">Active</option>
            <option value="inactive">Inactive</option>
            <option value="blocked">Blocked</option>
          </select>
        </div>

        <div v-if="isManagerOrAdmin">
          <div>
            <label class="text-sm font-medium text-gray-700 dark:text-gray-300 block mb-1">Assigned To</label>
            <select
              v-model="filterAssignedTo"
              class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
            >
              <option value="">All Technicians</option>
              <option value="all">Unassigned</option>
            </select>
          </div>
        </div>
      </div>
    </div>

    <!-- Customers Table -->
    <div v-if="loading" class="py-12 text-center">
      <div class="animate-spin h-8 w-8 mx-auto border-4 border-gray-200 border-t-primary-600 rounded-full"></div>
      <p class="mt-4 text-gray-500 dark:text-gray-400">Loading customers...</p>
    </div>

    <div v-else class="overflow-x-auto">
      <table class="min-w-full divide-y divide-gray-200 dark:divide-slate-700">
        <thead class="bg-gray-50 dark:bg-slate-800">
          <tr>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">#</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Name</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Email</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Phone</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Company</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Assigned</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Services</th>
            <th scope="col" class="relative px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Actions</th>
          </tr>
        </thead>
        <tbody class="bg-white dark:bg-slate-800">
          <tr v-for="customer in filteredCustomers" :key="customer.id" class="hover:bg-gray-50 dark:hover:bg-slate-700">
            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900 dark:text-white">
              {{ customer.id }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              <div class="flex items-center gap-2">
                <div class="h-8 w-8 rounded-full bg-primary-100 flex items-center justify-center">
                  <span class="text-primary-600 font-medium text-sm uppercase">
                    {{ getCustomerInitialLetter(customer) }}
                  </span>
                </div>
                <div>
                  <p class="font-medium text-gray-900 dark:text-white truncate max-w-xs">{{ getCustomerFullName(customer) }}</p>
                  <p class="text-xs text-gray-400 dark:text-gray-500">{{ customer.email }}</p>
                </div>
              </div>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ customer.phone || '-' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ customer.company_name || '-' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap">
              <span
                v-if="customer.assigned_technician"
                class="inline-flex items-center rounded-md bg-primary-100 px-2 py-1 text-xs font-medium text-primary-600 dark:bg-primary-900 dark:text-primary-300"
              >
                <svg class="h-3.5 w-3.5 me-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12l4-4m0 0l-4-4m4 4H4" />
                </svg>
                {{ customer.assigned_technician.name }}
              </span>
              <span v-else class="inline-flex items-center rounded-md bg-gray-200 px-2 py-1 text-xs font-medium text-gray-500 dark:bg-slate-600 dark:text-gray-400">Unassigned</span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ customer.service_count || 0 }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
              <div class="flex gap-2">
                <button
                  @click="viewCustomer(customer.id)"
                  class="text-primary-600 hover:text-primary-700 dark:text-primary-400 dark:hover:text-primary-300 underline"
                >
                  View
                </button>
                <button
                  @click="editCustomer(customer.id)"
                  class="text-yellow-600 hover:text-yellow-700 dark:text-yellow-500 dark:hover:text-yellow-400 underline"
                >
                  Edit
                </button>
              </div>
            </td>
          </tr>
          <tr v-if="filteredCustomers.length === 0">
            <td colspan="8" class="px-6 py-12 text-center text-gray-500 dark:text-gray-400">
              No customers found
            </td>
          </tr>
        </tbody>
      </table>

      <!-- Pagination -->
      <div class="flex items-center justify-between px-6 py-4">
        <p class="text-sm text-gray-500 dark:text-gray-400">
          Showing {{ pagination.start }}–{{ pagination.end }} of {{ pagination.total }} customers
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
const filterAssignedTo = ref<string | null>(null)
const loading = ref(true)

// Helper functions for customer name display
const getCustomerFullName = (customer: any) => {
  return customer.fullName || customer.name ||
    [customer.firstName, customer.lastName].filter(Boolean).join(' ') ||
    'Unknown Customer'
}

const getCustomerInitialLetter = (customer: any) => {
  const fullName = getCustomerFullName(customer)
  return fullName.charAt(0).toUpperCase()
}

const pagination = ref({
  page: 1,
  pageSize: 20,
  total: 0,
  totalPages: 1,
  start: 1,
  end: 20,
})

// Get computed filtered customers from the store
const filteredCustomers = computed(() => {
  const allCustomers = store.customers.items
  let results = [...allCustomers]

  // Filter by search
  if (search.value) {
    const term = search.value.toLowerCase()
    results = results.filter(
      (c) =>
        getCustomerFullName(c).toLowerCase().includes(term) ||
        (c.email && c.email.toLowerCase().includes(term)) ||
        (c.company_name && c.company_name.toLowerCase().includes(term)) ||
        c.phone.toLowerCase().includes(term)
    )
  }

  // Filter by status
  if (filterStatus.value) {
    results = results.filter((c) => c.status === filterStatus.value)
  }

  // Filter by assigned technician
  if (filterAssignedTo.value) {
    if (filterAssignedTo.value === 'all') {
      results = results.filter((c) => !c.assigned_technician)
    } else {
      results = results.filter(
        (c) => c.assigned_technician?.id === filterAssignedTo.value
      )
    }
  }

  // Apply pagination
  const start = (pagination.value.page - 1) * pagination.value.pageSize + 1
  const end = Math.min(start + pagination.value.pageSize - 1, results.length)
  results = results.slice(start - 1, start - 1 + pagination.value.pageSize)

  return results
})

// Computed properties
const isManagerOrAdmin = computed(() => {
  const user = authStore.user.value
  if (!user) return false
  return ['admin', 'manager'].includes(user.role)
})

// Methods
const fetchCustomers = async () => {
  loading.value = true
  try {
    const data = await store.fetchCustomers({
      search: search.value,
      status: filterStatus.value,
      page: pagination.value.page,
      page_size: pagination.value.pageSize,
    })
    pagination.value = data.pagination
    // Store customers in the store for reactivity
    store.setCustomers(data.customers)
  } catch (error) {
    console.error('Failed to fetch customers:', error)
  } finally {
    loading.value = false
  }
}

const prevPage = () => {
  if (pagination.value.page > 1) {
    pagination.value.page--
    fetchCustomers()
  }
}

const nextPage = () => {
  if (pagination.value.page < pagination.value.totalPages) {
    pagination.value.page++
    fetchCustomers()
  }
}

const navigateTo = (path: string) => {
  router.push(path)
}

const viewCustomer = (id: string) => {
  router.push(`/customers/${id}`)
}

const editCustomer = (id: string) => {
  router.push(`/customers/${id}/edit`)
}

// Lifecycle
onMounted(() => {
  fetchCustomers()
})
</script>

<style scoped>
</style>