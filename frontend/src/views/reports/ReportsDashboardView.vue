<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">Reports</h1>
        <p class="text-gray-500 dark:text-gray-400">
          View business reports and analytics.
        </p>
      </div>

      <div class="flex items-center gap-3">
        <select
          v-model="reportType"
          class="rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100"
        >
          <option value="revenue-summary">Revenue Summary</option>
          <option value="financial-summary">Financial Summary</option>
          <option value="customer-analysis">Customer Analysis</option>
          <option value="service-performance">Service Performance</option>
          <option value="lead-conversion">Lead Conversion</option>
        </select>
      </div>
    </div>

    <!-- Reports Content -->
    <div v-if="loading" class="py-12 text-center">
      <div class="animate-spin h-8 w-8 mx-auto border-4 border-gray-200 border-t-primary-600 rounded-full"></div>
      <p class="mt-4 text-gray-500 dark:text-gray-400">Loading reports...</p>
    </div>

    <div v-else>
      <div v-if="reportType === 'revenue-summary'" class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
        <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Revenue Summary</h2>

        <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-3x font-bold text-primary-600">${{ totalRevenue }}</div>
            <div class="text-sm text-gray-500 dark:text-gray-400 mt-1">Total Revenue</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-3x font-bold text-green-600">${{ totalPaid }}</div>
            <div class="text-sm text-gray-500 dark:text-gray-400 mt-1">Total Paid</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-3x font-bold text-orange-600">${{ totalOutstanding }}</div>
            <div class="text-sm text-gray-500 dark:text-gray-400 mt-1">Outstanding</div>
          </div>
        </div>

        <div class="mt-6">
          <h3 class="text-semibold text-gray-900 dark:text-white mb-3">Revenue by Period</h3>
          <select
            v-model="revenuePeriod"
            class="w-full rounded-md border border-gray-300 dark:border-slate-600 dark:bg-slate-700 px-3 py-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500 dark:text-gray-100 mb-4"
          >
            <option value="7">Last 7 Days</option>
            <option value="30" selected>Last 30 Days</option>
            <option value="90">Last 90 Days</option>
            <option value="365">Last 365 Days</option>
          </select>
          <canvas id="revenueChart" class="h-64 w-full"></canvas>
        </div>
      </div>

      <div v-else-if="reportType === 'financial-summary'" class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
        <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Financial Summary</h2>

        <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-primary-600">${{ totalRevenue }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Revenue</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-green-600">${{ totalCosts }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Costs</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-blue-600">${{ totalProfit }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Profit</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-purple-600">${{ totalTax }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Tax</div>
          </div>
        </div>

        <div class="mt-6">
          <h3 class="text-semibold text-gray-900 dark:text-white mb-3">Expense Breakdown</h3>
          <canvas id="expenseChart" class="h-64 w-full"></canvas>
        </div>
      </div>

      <div v-else-if="reportType === 'customer-analysis'" class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
        <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Customer Analysis</h2>

        <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-primary-600">{{ totalCustomers }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Total Customers</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-green-600">{{ activeCustomers }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Active</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-orange-600">{{ inactiveCustomers }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Inactive</div>
          </div>
        </div>

        <div class="mt-6">
          <h3 class="text-semibold text-gray-900 dark:text-white mb-3">Customer Growth</h3>
          <canvas id="customerGrowthChart" class="h-64 w-full"></canvas>
        </div>
      </div>

      <div v-else-if="reportType === 'service-performance'" class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
        <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Service Performance</h2>

        <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-primary-600">{{ totalServicesCompleted }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Services Completed</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-green-600">{{ avgServiceRating }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Avg Rating</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-orange-600">{{ avgServiceDuration }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Avg Duration</div>
          </div>
        </div>

        <div class="mt-6">
          <h3 class="text-semibold text-gray-900 dark:text-white mb-3">Services by Category</h3>
          <canvas id="servicesByCategoryChart" class="h-64 w-full"></canvas>
        </div>
      </div>

      <div v-else-if="reportType === 'lead-conversion'" class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
        <h2 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Lead Conversion</h2>

        <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-primary-600">{{ totalLeads }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Total Leads</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-green-600">{{ convertedLeads }}</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Converted</div>
          </div>
          <div class="bg-gray-50 dark:bg-slate-800 rounded-lg p-4">
            <div class="text-2x font-bold text-orange-600">{{ conversionRate }}%</div>
            <div class="text-xs text-gray-500 dark:text-gray-400">Conversion Rate</div>
          </div>
        </div>

        <div class="mt-6">
          <h3 class="text-semibold text-gray-900 dark:text-white mb-3">Conversion Funnel</h3>
          <canvas id="conversionFunnelChart" class="h-64 w-full"></canvas>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'

const reportType = ref('revenue-summary')
const revenuePeriod = ref('30')
const loading = ref(true)

// Mock data - will be replaced with API calls
const totalRevenue = ref(0)
const totalPaid = ref(0)
const totalOutstanding = ref(0)
const totalCustomers = ref(0)
const activeCustomers = ref(0)
const inactiveCustomers = ref(0)
const totalServicesCompleted = ref(0)
const avgServiceRating = ref(0)
const avgServiceDuration = ref(0)
const totalLeads = ref(0)
const convertedLeads = ref(0)
const conversionRate = ref(0)

// Initialize charts when component mounts
onMounted(async () => {
  // Fetch report data from API
  try {
    const response = await fetch('/api/reports/revenue-summary?period=30')
    if (response.ok) {
      const data = await response.json()
      totalRevenue.value = data.total_revenue || 0
      totalPaid.value = data.total_paid || 0
      totalOutstanding.value = data.total_outstanding || 0
    }
  } catch (error) {
    console.error('Failed to fetch revenue summary:', error)
  }

  // Initialize charts
  initRevenueChart()
  initExpenseChart()
  initCustomerGrowthChart()
  initServicesByCategoryChart()
  initConversionFunnelChart()
})
</script>

<style scoped>
</style>