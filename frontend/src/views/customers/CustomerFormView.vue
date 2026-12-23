<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">
          {{ isEdit ? 'Edit Customer' : 'New Customer' }}
        </h1>
        <p class="text-gray-500 dark:text-gray-400">
          {{ isEdit ? 'Update customer details' : 'Add a new customer' }}
        </p>
      </div>
    </div>

    <!-- Form -->
    <div class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
      <form @submit.prevent="handleSubmit" class="space-y-6">
        <!-- Basic Info -->
        <div>
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Customer Information</h3>
          <div class="grid grid-cols-1 gap-6 sm:grid-cols-2">
            <div>
              <label for="firstName" class="block text-sm font-medium text-gray-700 dark:text-gray-200">First Name</label>
              <input v-model="form.firstName" type="text" id="firstName" required
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
            <div>
              <label for="lastName" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Last Name</label>
              <input v-model="form.lastName" type="text" id="lastName" required
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
            <div>
              <label for="email" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Email</label>
              <input v-model="form.email" type="email" id="email"
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
            <div>
              <label for="phone" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Phone</label>
              <input v-model="form.phone" type="text" id="phone"
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
          </div>
        </div>

        <!-- Company Info -->
        <div>
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Company Details</h3>
          <div class="grid grid-cols-1 gap-6 sm:grid-cols-2">
            <div>
              <label for="company" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Company Name</label>
              <input v-model="form.company" type="text" id="company"
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
            <div>
              <label for="taxId" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Tax ID</label>
              <input v-model="form.taxId" type="text" id="taxId"
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
          </div>
        </div>

        <!-- Address -->
        <div>
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Address</h3>
          <div class="space-y-4">
            <div>
              <label for="address" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Address</label>
              <textarea v-model="form.address" id="address" rows="2"
                        class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500"></textarea>
            </div>
            <div class="grid grid-cols-1 gap-6 sm:grid-cols-3">
              <div>
                <label for="city" class="block text-sm font-medium text-gray-700 dark:text-gray-200">City</label>
                <input v-model="form.city" type="text" id="city"
                       class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
              </div>
              <div>
                <label for="state" class="block text-sm font-medium text-gray-700 dark:text-gray-200">State</label>
                <input v-model="form.state" type="text" id="state"
                       class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
              </div>
              <div>
                <label for="zip" class="block text-sm font-medium text-gray-700 dark:text-gray-200">ZIP Code</label>
                <input v-model="form.zip" type="text" id="zip"
                       class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
              </div>
            </div>
          </div>
        </div>

        <!-- Notes -->
        <div>
          <label for="notes" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Notes</label>
          <textarea v-model="form.notes" id="notes" rows="3"
                    class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                    placeholder="Additional notes about this customer..."></textarea>
        </div>

        <!-- Actions -->
        <div class="flex justify-end gap-3">
          <button type="button" @click="goBack" class="px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-md hover:bg-gray-50 dark:bg-slate-800 dark:text-gray-200 dark:border-slate-600 dark:hover:bg-slate-700">
            Cancel
          </button>
          <button type="submit" :disabled="loading"
                  class="px-4 py-2 text-sm font-medium text-white bg-primary-500 border border-transparent rounded-md hover:bg-primary-600 focus:outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-50">
            {{ loading ? 'Saving...' : 'Save' }}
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
const { getCustomer, updateCustomer, createCustomer } = useApi()

const loading = ref(false)
const isEdit = computed(() => !!route.params.id)

const form = ref({
  firstName: '',
  lastName: '',
  email: '',
  phone: '',
  company: '',
  taxId: '',
  address: '',
  city: '',
  state: '',
  zip: '',
  notes: '',
})

const loadCustomer = async () => {
  if (isEdit.value && route.params.id) {
    try {
      const response = await getCustomer(route.params.id as string)
      const customer = response.data
      form.value = {
        firstName: customer.name?.firstName || customer.firstName || '',
        lastName: customer.name?.lastName || customer.lastName || '',
        email: customer.email || '',
        phone: customer.phone || '',
        company: customer.company || '',
        taxId: customer.taxId || '',
        address: customer.address || '',
        city: customer.city || '',
        state: customer.state || '',
        zip: customer.zip || '',
        notes: customer.notes || '',
      }
    } catch (error) {
      console.error('Failed to load customer:', error)
    }
  }
}

const handleSubmit = async () => {
  loading.value = true
  try {
    if (isEdit.value && route.params.id) {
      await updateCustomer(route.params.id as string, form.value)
    } else {
      await createCustomer(form.value)
    }
    router.push('/customers')
  } catch (error) {
    console.error('Failed to save customer:', error)
  } finally {
    loading.value = false
  }
}

const goBack = () => {
  router.back()
}

onMounted(() => {
  loadCustomer()
})
</script>

<style scoped>
</style>