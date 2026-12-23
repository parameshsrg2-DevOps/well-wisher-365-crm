<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">
          {{ isEdit ? 'Edit Invoice' : 'New Invoice' }}
        </h1>
        <p class="text-gray-500 dark:text-gray-400">
          {{ isEdit ? 'Update invoice details' : 'Create a new invoice' }}
        </p>
      </div>
    </div>

    <!-- Form -->
    <div class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
      <form @submit.prevent="handleSubmit" class="space-y-6">
        <!-- Customer Info -->
        <div>
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Customer</h3>
          <div class="grid grid-cols-1 gap-6 sm:grid-cols-2">
            <div>
              <label for="customer" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Customer</label>
              <select v-model="form.customerId" id="customer" required
                      class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500">
                <option value="">Select customer</option>
                <option v-for="customer in customers" :key="customer.id" :value="customer.id">
                  {{ customer.name }}
                </option>
              </select>
            </div>
          </div>
        </div>

        <!-- Invoice Items -->
        <div>
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Items</h3>
          <div class="space-y-4">
            <div v-for="(item, index) in form.items" :key="index" class="grid grid-cols-1 gap-4 sm:grid-cols-5">
              <div class="sm:col-span-2">
                <select v-model="item.serviceId"
                        class="block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500">
                  <option value="">Select service</option>
                  <option v-for="service in services" :key="service.id" :value="service.id">
                    {{ service.name }}
                  </option>
                </select>
              </div>
              <div>
                <input v-model="item.quantity" type="number" min="1" :disabled="!item.serviceId" required
                       class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
              </div>
              <div>
                <input v-model="item.unitPrice" type="number" min="0" step="0.01" :disabled="!item.serviceId" required
                       class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                       placeholder="Price" />
              </div>
              <div class="flex items-end">
                <button type="button" @click="removeItem(index)"
                        class="px-3 py-1 text-sm text-red-600 hover:bg-red-50 dark:text-red-400 dark:hover:bg-red-900/20 rounded-md">
                  ×
                </button>
              </div>
            </div>
          </div>
          <button type="button" @click="addItem"
                  class="mt-2 px-4 py-2 text-sm text-gray-700 bg-gray-100 border border-gray-300 rounded-md hover:bg-gray-200 dark:bg-slate-700 dark:text-gray-200 dark:border-slate-600 dark:hover:bg-slate-600">
            + Add Item
          </button>
        </div>

        <!-- Invoice Details -->
        <div>
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Invoice Details</h3>
          <div class="grid grid-cols-1 gap-6 sm:grid-cols-2">
            <div>
              <label for="invoiceDate" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Invoice Date</label>
              <input v-model="form.invoiceDate" type="date" id="invoiceDate" required
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
            <div>
              <label for="dueDate" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Due Date</label>
              <input v-model="form.dueDate" type="date" id="dueDate" required
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
          </div>
        </div>

        <!-- Notes -->
        <div>
          <label for="notes" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Notes</label>
          <textarea v-model="form.notes" id="notes" rows="2"
                    class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                    placeholder="Additional notes..."></textarea>
        </div>

        <!-- Summary -->
        <div class="border-t pt-4">
          <div class="flex justify-end gap-8">
            <div class="text-right">
              <div class="text-sm text-gray-600 dark:text-gray-400">Subtotal</div>
              <div class="text-lg font-semibold text-gray-900 dark:text-white">{{ formatCurrency(subtotal) }}</div>
            </div>
            <div class="text-right">
              <div class="text-sm text-gray-600 dark:text-gray-400">Tax Rate</div>
              <div class="text-lg font-semibold text-gray-900 dark:text-white">{{ form.taxRate }}%</div>
            </div>
            <div class="text-right">
              <div class="text-sm text-gray-600 dark:text-gray-400">Tax</div>
              <div class="text-lg font-semibold text-gray-900 dark:text-white">{{ formatCurrency(tax) }}</div>
            </div>
            <div class="text-right">
              <div class="text-sm text-gray-600 dark:text-gray-400">Total</div>
              <div class="text-2xl font-bold text-primary-600 dark:text-primary-400">{{ formatCurrency(total) }}</div>
            </div>
          </div>
        </div>

        <!-- Actions -->
        <div class="flex justify-end gap-3">
          <button type="button" @click="goBack" class="px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-md hover:bg-gray-50 dark:bg-slate-800 dark:text-gray-200 dark:border-slate-600 dark:hover:bg-slate-700">
            Cancel
          </button>
          <button type="submit" :disabled="loading"
                  class="px-4 py-2 text-sm font-medium text-white bg-primary-500 border border-transparent rounded-md hover:bg-primary-600 focus:outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-50">
            {{ loading ? 'Creating...' : 'Create Invoice' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useApi } from '@/composables'

const route = useRoute()
const router = useRouter()
const { getCustomer, getCustomers, getService, getServices, createInvoice, updateInvoice } = useApi()

const loading = ref(false)
const isEdit = computed(() => !!route.params.id)
const customers = ref<Array<{ id: string; name: string }>>([])
const services = ref<Array<{ id: string; name: string; price: number }>>([])

const form = ref({
  customerId: '',
  items: Array(1).fill({
    serviceId: '',
    quantity: 1,
    unitPrice: 0,
  }),
  invoiceDate: new Date().toISOString().split('T')[0],
  dueDate: '',
  taxRate: 10,
  notes: '',
})

const subtotal = computed(() => {
  return form.value.items.reduce((sum, item) => {
    return sum + (item.quantity * item.unitPrice)
  }, 0)
})

const tax = computed(() => {
  return subtotal.value * (form.value.taxRate / 100)
})

const total = computed(() => {
  return subtotal.value + tax.value
})

const formatCurrency = (amount: number) => {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
  }).format(amount)
}

const loadCustomers = async () => {
  try {
    const response = await getCustomers()
    customers.value = response.data.map((c: any) => ({
      id: c.id || c._id,
      name: c.name?.firstName ? `${c.name.firstName} ${c.name.lastName}` : c.company || c.name,
    }))
  } catch (error) {
    console.error('Failed to load customers:', error)
  }
}

const loadServices = async () => {
  try {
    const response = await getServices()
    services.value = response.data.map((s: any) => ({
      id: s.id,
      name: s.name,
      price: s.price,
    }))
  } catch (error) {
    console.error('Failed to load services:', error)
  }
}

const loadService = async (serviceId: string) => {
  if (serviceId && services.value.length) {
    const service = services.value.find(s => s.id === serviceId)
    if (service) {
      return service.price
    }
  }
  try {
    const response = await getService(serviceId)
    return response.data.price
  } catch {
    return 0
  }
}

const addItem = () => {
  form.value.items.push({
    serviceId: '',
    quantity: 1,
    unitPrice: 0,
  })
}

const removeItem = (index: number) => {
  form.value.items.splice(index, 1)
}

const loadInvoice = async () => {
  if (isEdit.value && route.params.id) {
    try {
      const response = await updateInvoice(route.params.id as string, {})
      form.value = response.data
    } catch (error) {
      console.error('Failed to load invoice:', error)
    }
  }
}

const handleServiceChange = async (index: number) => {
  const price = await loadService(form.value.items[index].serviceId)
  form.value.items[index].unitPrice = price
}

const handleSubmit = async () => {
  loading.value = true
  try {
    if (isEdit.value && route.params.id) {
      await updateInvoice(route.params.id as string, form.value)
    } else {
      await createInvoice(form.value)
    }
    router.push('/invoices')
  } catch (error) {
    console.error('Failed to save invoice:', error)
  } finally {
    loading.value = false
  }
}

const goBack = () => {
  router.back()
}

onMounted(async () => {
  await Promise.all([loadCustomers(), loadServices()])
  form.value.dueDate = new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString().split('T')[0]
  await loadInvoice()
})
</script>

<style scoped>
</style>