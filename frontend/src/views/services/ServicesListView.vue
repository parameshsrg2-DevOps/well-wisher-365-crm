<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Services</h1>
        <p class="text-gray-500 dark:text-gray-400">
          Manage service offerings and jobs.
        </p>
      </div>

      <div class="flex items-center gap-3">
        <button
          @click="navigateTo('/services/new')"
          class="inline-flex items-center gap-2 rounded-md bg-primary-600 px-4 py-2 text-sm font-medium text-white shadow-sm hover:bg-primary-700 dark:bg-primary-500 dark:text-primary-100 dark:hover:bg-primary-400 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-2"
        >
          <svg class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
          </svg>
          New Service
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
            placeholder="Service name or type"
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
            <option value="scheduled">Scheduled</option>
            <option value="in-progress">In Progress</option>
            <option value="completed">Completed</option>
            <option value="cancelled">Cancelled</option>
          </select>
        </div>

        <div>
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300 block mb-1">Category</label>
          <select
            v-model="filterCategory"
            class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
          >
            <option value="">All Categories</option>
            <option v-for="category in availableCategories" :key="category.id" :value="category.id">
              {{ category.name }}
            </option>
          </select>
        </div>

        <div v-if="isTechnicianOrAdmin">
          <div>
            <label class="text-sm font-medium text-gray-700 dark:text-gray-300 block mb-1">Technician</label>
            <select
              v-model="filterTechnician"
              class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
            >
              <option value="">All Technicians</option>
              <option value="all">Unassigned</option>
            </select>
          </div>
        </div>
      </div>
    </div>

    <!-- Services Table -->
    <div v-if="loading" class="py-12 text-center">
      <div class="animate-spin h-8 w-8 mx-auto border-4 border-gray-200 border-t-primary-600 rounded-full"></div>
      <p class="mt-4 text-gray-500 dark:text-gray-400">Loading services...</p>
    </div>

    <div v-else class="overflow-x-auto">
      <table class="min-w-full divide-y divide-gray-200 dark:divide-slate-700">
        <thead class="bg-gray-50 dark:bg-slate-800">
          <tr>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">#</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Service</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Category</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Customer</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Technician</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Status</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Scheduled</th>
            <th scope="col" class="relative px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Actions</th>
          </tr>
        </thead>
        <tbody class="bg-white dark:bg-slate-800">
          <tr v-for="service in filteredServices" :key="service.id" class="hover:bg-gray-50 dark:hover:bg-slate-700">
            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900 dark:text-white">
              {{ service.id }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              <div class="flex items-center gap-2">
                <div class="h-8 w-8 rounded-full bg-primary-100 flex items-center justify-center">
                  <svg class="h-4 w-4 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7V5h4v12h-4v-7l-7 7V5h-4v12H5V5h4z" />
                  </svg>
                </div>
                <span class="font-medium text-gray-900 dark:text-white truncate max-w-xs">{{ service.title }}</span>
              </div>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ service.category_name || '-' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ service.customer_name || 'Unassigned' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap">
              <span
                v-if="service.assigned_technician"
                class="inline-flex items-center rounded-md bg-primary-100 px-2 py-1 text-xs font-medium text-primary-600 dark:bg-primary-900 dark:text-primary-300"
              >
                <svg class="h-3.5 w-3.5 me-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12l4-4m0 0l-4-4m4 4H4" />
                </svg>
                {{ service.assigned_technician.name }}
              </span>
              <span v-else class="inline-flex items-center rounded-md bg-gray-200 px-2 py-1 text-xs font-medium text-gray-500 dark:bg-slate-600 dark:text-gray-400">Unassigned</span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              <span
                :class="['px-2', 'py-1', roundedClass, 'text-xs font-medium', statusClass]"
              >
                {{ service.status_display }}
              </span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ service.scheduled_at ? new Date(service.scheduled_at).toLocaleDateString() : 'Not scheduled' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
              <div class="flex gap-2">
                <button
                  @click="viewService(service.id)"
                  class="text-primary-600 hover:text-primary-700 dark:text-primary-400 dark:hover:text-primary-300 underline"
                >
                  View
                </button>
                <button
                  @click="editService(service.id)"
                  class="text-yellow-600 hover:text-yellow-700 dark:text-yellow-500 dark:hover:text-yellow-400 underline"
                >
                  Edit
                </button>
              </div>
            </td>
          </tr>
          <tr v-if="filteredServices.length === 0">
            <td colspan="8" class="px-6 py-12 text-center text-gray-500 dark:text-gray-400">
              No services found
            </td>
          </tr>
        </tbody>
      </table>

      <!-- Pagination -->
      <div class="flex items-center justify-between px-6 py-4">
        <p class="text-sm text-gray-500 dark:text-gray-400">
          Showing {{ pagination.start }}–{{ pagination.end }} of {{ pagination.total }} services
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
const filterCategory = ref<string | null>(null)
const filterTechnician = ref<string | null>(null)
const loading = ref(true)

// Available categories from constants
const availableCategories = [
  { id: 'termit-pre', name: 'Termite Control (Pre-Construction)' },
  { id: 'termit-post', name: 'Termite Control (Post-Construction)' },
  { id: 'cockroach', name: 'Cockroach Control' },
  { id: 'bedbug', name: 'Bed Bug Control' },
  { id: 'mosquito', name: 'Mosquito Control' },
  { id: 'rodent', name: 'Rodent Control' },
  { id: 'wood-borer', name: 'Wood Borer Control' },
  { id: 'disinfection', name: 'General Disinfection' },
]

const pagination = ref({
  page: 1,
  pageSize: 20,
  total: 0,
  totalPages: 1,
})

// Get computed filtered services from the store
const filteredServices = computed(() => {
  const allServices = store.services.items
  let results = [...allServices]

  // Filter by search
  if (search.value) {
    const term = search.value.toLowerCase()
    results = results.filter(
      (s) =>
        s.title.toLowerCase().includes(term) ||
        (s.category && s.category.toLowerCase().includes(term))
    )
  }

  // Filter by status
  if (filterStatus.value) {
    results = results.filter((s) => s.status === filterStatus.value)
  }

  // Filter by category
  if (filterCategory.value) {
    results = results.filter((s) => s.category === filterCategory.value)
  }

  // Filter by assigned technician
  if (filterTechnician.value) {
    if (filterTechnician.value === 'all') {
      results = results.filter((s) => !s.assigned_technician)
    } else {
      results = results.filter(
        (s) => s.assigned_technician?.id === filterTechnician.value
      )
    }
  }

  // Apply pagination
  const start = (pagination.value.page - 1) * pagination.value.pageSize
  const end = start + pagination.value.pageSize
  results = results.slice(start, end)

  return results
})

// Computed properties
const statusClass = computed(() => {
  const status = filteredServices.value?.[0]?.status || 'scheduled'
  const mapping: Record<string, string> = {
    scheduled: 'bg-primary-100 text-primary-600 dark:bg-primary-900 dark:text-primary-300',
    'in-progress': 'bg-orange-100 text-orange-600 dark:bg-orange-900 dark:text-orange-300',
    completed: 'bg-green-100 text-green-600 dark:bg-green-900 dark:text-green-300',
    cancelled: 'bg-red-100 text-red-600 dark:bg-red-900 dark:text-red-300',
  }
  return mapping[status] || mapping.scheduled
})

const roundedClass = computed(() => {
  return 'rounded'
})

const isTechnicianOrAdmin = computed(() => {
  const user = authStore.user.value
  if (!user) return false
  return ['technician', 'admin'].includes(user.role)
})

// Methods
const fetchServices = async () => {
  loading.value = true
  try {
    const data = await store.fetchServices({
      search: search.value,
      status: filterStatus.value,
      category: filterCategory.value,
      technician_id: filterTechnician.value === 'all' ? null : undefined,
      page: pagination.value.page,
      page_size: pagination.value.pageSize,
    })
    pagination.value = data.pagination
    store.setServices(data.services)
  } catch (error) {
    console.error('Failed to fetch services:', error)
  } finally {
    loading.value = false
  }
}

const prevPage = () => {
  if (pagination.value.page > 1) {
    pagination.value.page--
    fetchServices()
  }
}

const nextPage = () => {
  if (pagination.value.page < pagination.value.totalPages) {
    pagination.value.page++
    fetchServices()
  }
}

const navigateTo = (path: string) => {
  router.push(path)
}

const viewService = (id: string) => {
  router.push(`/services/${id}`)
}

const editService = (id: string) => {
  router.push(`/services/${id}/edit`)
}

// Lifecycle
onMounted(() => {
  fetchServices()
})
</script>

<style scoped>
</style>