<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Dashboard</h1>
        <p class="text-gray-500 dark:text-gray-400">
          Welcome back! Here's what's happening with your business today.
        </p>
      </div>

      <div class="flex items-center gap-3">
        <button
          @click="refreshData"
          :disabled="loading"
          class="inline-flex items-center gap-2 rounded-md bg-white px-4 py-2 text-sm font-medium text-gray-700 shadow-sm hover:bg-gray-50 dark:bg-slate-800 dark:text-gray-200 dark:hover:bg-slate-700 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-2"
        >
          <svg v-if="!loading" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582M20 20V14l-1-1H15" />
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 10a4 4 0 11-2 0 4 4 0 012 0zM6 18h12v-2H6v2z" />
          </svg>
          <svg v-else class="h-5 w-5 animate-spin" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582M20 20V14l-1-1H15" />
          </svg>
          Refresh
        </button>
      </div>
    </div>

    <!-- Stats Cards Row -->
    <div class="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
      <StatCard
        title="Total Leads"
        :value="stats.totalLeads"
        :change="stats.leadsChange"
        :loading="loading"
        icon="UserGroupIcon"
      />
      <StatCard
        title="Total Customers"
        :value="stats.totalCustomers"
        :change="stats.customersChange"
        :loading="loading"
        icon="UsersIcon"
      />
      <StatCard
        title="Total Services"
        :value="stats.totalServices"
        :change="stats.servicesChange"
        :loading="loading"
        icon="WrenchIcon"
      />
      <StatCard
        title="Revenue"
        :value="stats.totalRevenue"
        :change="stats.revenueChange"
        currency="USD"
        :loading="loading"
        icon="CurrencyDollarIcon"
      />
    </div>

    <!-- Charts Row -->
    <div class="grid grid-cols-1 gap-6 lg:grid-cols-2">
      <!-- Revenue Trend Chart -->
      <div class="col-span-1 bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white">Revenue Trend</h3>
          <select v-model="revenuePeriod" @change="fetchRevenueData" class="rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 text-sm">
            <option value="7">Last 7 Days</option>
            <option value="30" selected>Last 30 Days</option>
            <option value="90">Last 90 Days</option>
          </select>
        </div>
        <div class="h-64">
          <LineChart :chart-data="revenueChartData" :options="chartOptions" />
        </div>
      </div>

      <!-- Leads Pipeline Chart -->
      <div class="col-span-1 bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
        <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Leads Pipeline</h3>
        <div class="h-64">
          <PieChart :chart-data="leadsChartData" :options="chartOptions" />
        </div>
      </div>
    </div>

    <!-- Kanban Board -->
    <div class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
      <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Lead Pipeline</h3>
      <div class="overflow-x-auto">
        <div class="flex space-x-4">
          <div
            v-for="stage in leadStages"
            :key="stage.status"
            class="flex-1 min-w-[200px] bg-gray-50 dark:bg-slate-700 rounded-lg p-4"
          >
            <h4 class="text-sm font-medium text-gray-600 dark:text-gray-300 mb-2">
              {{ stage.label }} <span class="ml-1 rounded-full bg-gray-200 px-2 py-0.5 text-xs font-semibold text-gray-700 dark:bg-slate-600 dark:text-gray-200">{{ stage.count }}</span>
            </h4>
            <div
              v-for="lead in stage.leads"
              :key="lead.id"
              class="mb-3 rounded-md border border-gray-200 bg-white dark:border-slate-600 dark:bg-slate-800 p-3 shadow-sm"
            >
              <p class="text-sm font-medium text-gray-900 dark:text-white">{{ lead.title }}</p>
              <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">{{ lead.customer_name }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Recent Activity -->
    <div class="grid grid-cols-1 gap-6 lg:grid-cols-3">
      <div class="lg:col-span-2 bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
        <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Recent Activity</h3>
        <div class="space-y-3">
          <div
            v-for="activity in recentActivities"
            :key="activity.id"
            class="flex items-start gap-3 p-3 rounded-md bg-gray-50 dark:bg-slate-700"
          >
            <div class="flex-shrink-0">
              <span
                class="inline-flex h-8 w-8 items-center justify-center rounded-full"
                :class="activity.type === 'service' ? 'bg-blue-100 text-blue-600' : 'bg-green-100 text-green-600'"
              >
                <svg v-if="activity.type === 'service'" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7V5h4v12h-4v-7l-7 7V5h-4v12H5V5h4z" />
                </svg>
                <svg v-else class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
                </svg>
              </span>
            </div>
            <div class="flex-1 min-w-0">
              <p class="text-sm font-medium text-gray-900 dark:text-white">{{ activity.title }}</p>
              <p class="text-xs text-gray-500 dark:text-gray-400">{{ activity.description }}</p>
              <p class="mt-1 text-xs text-gray-400 dark:text-gray-500">{{ activity.time_ago }}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Quick Actions -->
      <div class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
        <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Quick Actions</h3>
        <div class="space-y-2">
          <button
            @click="navigateTo('/leads/new')"
            class="w-full justify-start rounded-md px-3 py-2 text-sm font-medium text-gray-700 hover:bg-gray-50 dark:text-gray-200 dark:hover:bg-slate-700 flex items-center gap-2"
          >
            <svg class="h-5 w-5 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
            </svg>
            New Lead
          </button>
          <button
            @click="navigateTo('/customers/new')"
            class="w-full justify-start rounded-md px-3 py-2 text-sm font-medium text-gray-700 hover:bg-gray-50 dark:text-gray-200 dark:hover:bg-slate-700 flex items-center gap-2"
          >
            <svg class="h-5 w-5 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18 9v6m3-3H9m6-3a3 3 0 013 3v6m-9-6a3 3 0 013-3v6m0 0a3 3 0 01-3 3v6m0 0v-6" />
            </svg>
            New Customer
          </button>
          <button
            @click="navigateTo('/services/new')"
            class="w-full justify-start rounded-md px-3 py-2 text-sm font-medium text-gray-700 hover:bg-gray-50 dark:text-gray-200 dark:hover:bg-slate-700 flex items-center gap-2"
          >
            <svg class="h-5 w-5 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7V5h4v12h-4v-7l-7 7V5h-4v12H5V5h4z" />
            </svg>
            New Service
          </button>
          <button
            @click="navigateTo('/quotes/new')"
            class="w-full justify-start rounded-md px-3 py-2 text-sm font-medium text-gray-700 hover:bg-gray-50 dark:text-gray-200 dark:hover:bg-slate-700 flex items-center gap-2"
          >
            <svg class="h-5 w-5 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7V5h4v12h-4v-7l-7 7V5h-4v12H5V5h4z" />
            </svg>
            New Quote
          </button>
          <button
            @click="navigateTo('/invoices/new')"
            class="w-full justify-start rounded-md px-3 py-2 text-sm font-medium text-gray-700 hover:bg-gray-50 dark:text-gray-200 dark:hover:bg-slate-700 flex items-center gap-2"
          >
            <svg class="h-5 w-5 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7V5h4v12h-4v-7l-7 7V5h-4v12H5V5h4z" />
            </svg>
            New Invoice
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import LineChart from '@/components/charts/LineChart.vue'
import PieChart from '@/components/charts/PieChart.vue'
import StatCard from '@/components/cards/StatsCard.vue'
import { useApi } from '@/composables'

const router = useRouter()
const { getDashboardStats, getRevenueData, getLeadsPipeline } = useApi()

const loading = ref(false)
const revenuePeriod = ref('30')

const stats = ref({
  totalLeads: 0,
  leadsChange: 0,
  totalCustomers: 0,
  customersChange: 0,
  totalServices: 0,
  servicesChange: 0,
  totalRevenue: 0,
  revenueChange: 0,
})

const revenueChartData = ref({
  labels: [],
  datasets: [],
})

const leadsChartData = ref({
  labels: [],
  datasets: [],
})

const leadStages = computed(() => [
  { status: 'new', label: 'New', count: 0, leads: [] },
  { status: 'contacted', label: 'Contacted', count: 0, leads: [] },
  { status: 'qualified', label: 'Qualified', count: 0, leads: [] },
  { status: 'proposal', label: 'Proposal', count: 0, leads: [] },
  { status: 'negotiation', label: 'Negotiation', count: 0, leads: [] },
  { status: 'closed_won', label: 'Won', count: 0, leads: [] },
  { status: 'closed_lost', label: 'Lost', count: 0, leads: [] },
])

const recentActivities = ref([
  { id: 1, type: 'service', title: 'Service #S-1234', description: 'Plumbing repair completed for ABC Corp', time_ago: '2 hours ago' },
  { id: 2, type: 'invoice', title: 'Invoice #INV-2024-001', description: 'Generated invoice for DEF Ltd', time_ago: '4 hours ago' },
])

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: false,
    },
  },
}

const navigateTo = (path: string) => {
  router.push(path)
}

const fetchDashboardStats = async () => {
  loading.value = true
  try {
    const data = await getDashboardStats()
    stats.value = data
  } catch (error) {
    console.error('Failed to fetch stats:', error)
  } finally {
    loading.value = false
  }
}

const fetchRevenueData = async () => {
  try {
    const data = await getRevenueData(revenuePeriod.value)
    revenueChartData.value = {
      labels: data.labels,
      datasets: [{
        label: 'Revenue',
        data: data.values,
        borderColor: '#3b82f6',
        backgroundColor: 'rgba(59, 130, 246, 0.1)',
        fill: true,
        tension: 0.4,
      }],
    }
  } catch (error) {
    console.error('Failed to fetch revenue data:', error)
  }
}

const refreshData = async () => {
  await Promise.all([
    fetchDashboardStats(),
    fetchRevenueData(),
  ])
}

onMounted(async () => {
  await refreshData()
})
</script>

<style scoped>
</style>