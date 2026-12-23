<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Technicians</h1>
        <p class="text-gray-500 dark:text-gray-400">
          Manage your team of technicians.
        </p>
      </div>

      <div class="flex items-center gap-3">
        <button
          @click="navigateTo('/technicians/new')"
          class="inline-flex items-center gap-2 rounded-md bg-primary-600 px-4 py-2 text-sm font-medium text-white shadow-sm hover:bg-primary-700 dark:bg-primary-500 dark:text-primary-100 dark:hover:bg-primary-400 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-2"
        >
          <svg class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
          </svg>
          New Technician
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
            placeholder="Technician name or skills"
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
            <option value="available">Available</option>
            <option value="busy">Busy</option>
            <option value="on-leave">On Leave</option>
            <option value="offline">Offline</option>
          </select>
        </div>

        <div>
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300 block mb-1">Specialization</label>
          <select
            v-model="filterSpecialization"
            class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
          >
            <option value="">All Specializations</option>
            <option v-for="category in availableCategories" :key="category.id" :value="category.id">
              {{ category.name }}
            </option>
          </select>
        </div>
      </div>
    </div>

    <!-- Technicians Table -->
    <div v-if="loading" class="py-12 text-center">
      <div class="animate-spin h-8 w-8 mx-auto border-4 border-gray-200 border-t-primary-600 rounded-full"></div>
      <p class="mt-4 text-gray-500 dark:text-gray-400">Loading technicians...</p>
    </div>

    <div v-else class="overflow-x-auto">
      <table class="min-w-full divide-y divide-gray-200 dark:divide-slate-700">
        <thead class="bg-gray-50 dark:bg-slate-800">
          <tr>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">#</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Name</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Email</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Phone</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Specialization</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Status</th>
            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Availability</th>
            <th scope="col" class="relative px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400">Actions</th>
          </tr>
        </thead>
        <tbody class="bg-white dark:bg-slate-800">
          <tr v-for="technician in filteredTechnicians" :key="technician.id" class="hover:bg-gray-50 dark:hover:bg-slate-700">
            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900 dark:text-white">
              {{ technician.id }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              <div class="flex items-center gap-2">
                <div class="h-8 w-8 rounded-full bg-primary-100 flex items-center justify-center">
                  <span class="text-primary-600 font-medium text-sm uppercase">
                    {{ technician.name.initialLetter || technician.name.split(' ')[0].charAt(0) }}
                  </span>
                </div>
                <span class="font-medium text-gray-900 dark:text-white truncate max-w-xs">{{ technician.name.fullName }}</span>
              </div>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ technician.email || '-' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ technician.phone || '-' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ technician.specialization || 'General' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap">
              <span
                :class="['px-2', 'py-1', roundedClass, 'text-xs font-medium', statusClass]"
              >
                {{ technician.status_display }}
              </span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-300">
              {{ technician.is_available ? 'Available' : 'Busy' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
              <div class="flex gap-2">
                <button
                  @click="viewTechnician(technician.id)"
                  class="text-primary-600 hover:text-primary-700 dark:text-primary-400 dark:hover:text-primary-300 underline"
                >
                  View
                </button>
                <button
                  @click="editTechnician(technician.id)"
                  class="text-yellow-600 hover:text-yellow-700 dark:text-yellow-500 dark:hover:text-yellow-400 underline"
                >
                  Edit
                </button>
              </div>
            </td>
          </tr>
          <tr v-if="filteredTechnicians.length === 0">
            <td colspan="8" class="px-6 py-12 text-center text-gray-500 dark:text-gray-400">
              No technicians found
            </td>
          </tr>
        </tbody>
      </table>

      <!-- Pagination -->
      <div class="flex items-center justify-between px-6 py-4">
        <p class="text-sm text-gray-500 dark:text-gray-400">
          Showing {{ pagination.start }}–{{ pagination.end }} of {{ pagination.total }} technicians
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
const filterSpecialization = ref<string | null>(null)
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

// Get computed filtered technicians from the store
const filteredTechnicians = computed(() => {
  const allTechnicians = store.technicians.items
  let results = [...allTechnicians]

  // Filter by search
  if (search.value) {
    const term = search.value.toLowerCase()
    results = results.filter(
      (t) =>
        t.name.fullName.toLowerCase().includes(term) ||
        (t.skills && t.skills.some((s: any) => s.toLowerCase().includes(term)))
    )
  }

  // Filter by status
  if (filterStatus.value) {
    results = results.filter((t) => t.status === filterStatus.value)
  }

  // Filter by specialization
  if (filterSpecialization.value) {
    results = results.filter((t) => t.specialization === filterSpecialization.value)
  }

  // Apply pagination
  const start = (pagination.value.page - 1) * pagination.value.pageSize
  const end = start + pagination.value.pageSize
  results = results.slice(start, end)

  return results
})

// Computed properties
const statusClass = computed(() => {
  const status = filteredTechnicians.value?.[0]?.status || 'available'
  const mapping: Record<string, string> = {
    available: 'bg-green-100 text-green-600 dark:bg-green-900 dark:text-green-300',
    busy: 'bg-orange-100 text-orange-600 dark:bg-orange-900 dark:text-orange-300',
    'on-leave': 'bg-yellow-100 text-yellow-600 dark:bg-yellow-900 dark:text-yellow-300',
    offline: 'bg-red-100 text-red-600 dark:bg-red-900 dark:text-red-300',
  }
  return mapping[status] || mapping.available
})

const roundedClass = computed(() => 'rounded')

const isTechnicianOrAdmin = computed(() => {
  const user = authStore.user.value
  if (!user) return false
  return ['technician', 'admin'].includes(user.role)
})

// Methods
const fetchTechnicians = async () => {
  loading.value = true
  try {
    const data = await store.fetchTechnicians({
      search: search.value,
      status: filterStatus.value,
      specialization: filterSpecialization.value,
      page: pagination.value.page,
      page_size: pagination.value.pageSize,
    })
    pagination.value = data.pagination
    store.setTechnicians(data.technicians)
  } catch (error) {
    console.error('Failed to fetch technicians:', error)
  } finally {
    loading.value = false
  }
}

const prevPage = () => {
  if (pagination.value.page > 1) {
    pagination.value.page--
    fetchTechnicians()
  }
}

const nextPage = () => {
  if (pagination.value.page < pagination.value.totalPages) {
    pagination.value.page++
    fetchTechnicians()
  }
}

const navigateTo = (path: string) => {
  router.push(path)
}

const viewTechnician = (id: string) => {
  router.push(`/technicians/${id}`)
}

const editTechnician = (id: string) => {
  router.push(`/technicians/${id}/edit`)
}

// Lifecycle
onMounted(() => {
  fetchTechnicians()
})
</script>

<style scoped>
</style>