<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">
          {{ isEdit ? 'Edit Service' : 'New Service' }}
        </h1>
        <p class="text-gray-500 dark:text-gray-400">
          {{ isEdit ? 'Update service details' : 'Add a new service' }}
        </p>
      </div>
    </div>

    <!-- Form -->
    <div class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
      <form @submit.prevent="handleSubmit" class="space-y-6">
        <!-- Service Info -->
        <div>
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Service Details</h3>
          <div class="grid grid-cols-1 gap-6 sm:grid-cols-2">
            <div>
              <label for="name" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Service Name</label>
              <input v-model="form.name" type="text" id="name" required
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
            <div>
              <label for="category" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Category</label>
              <select v-model="form.category" id="category" required
                      class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500">
                <option value="">Select category</option>
                <option value="pest_control">Pest Control</option>
                <option value="termite">Termite Treatment</option>
                <option value="extermination">Extermination</option>
                <option value="prevention">Prevention</option>
                <option value="consultation">Consultation</option>
              </select>
            </div>
            <div>
              <label for="price" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Price (USD)</label>
              <input v-model="form.price" type="number" id="price" min="0" step="0.01" required
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
            <div>
              <label for="duration" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Duration (minutes)</label>
              <input v-model="form.duration" type="number" id="duration" min="1" required
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
          </div>
        </div>

        <!-- Description -->
        <div>
          <label for="description" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Description</label>
          <textarea v-model="form.description" id="description" rows="4"
                    class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                    placeholder="Detailed description of the service..."></textarea>
        </div>

        <!-- Status -->
        <div class="sm:col-span-2">
          <label for="status" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Status</label>
          <div class="mt-2 flex items-center space-x-6">
            <div class="flex items-center">
              <input v-model="form.isActive" type="checkbox" id="isActive" class="h-4 w-4 text-primary-500 focus:ring-primary-500 border-gray-300 rounded" />
              <label for="isActive" class="ml-2 text-sm text-gray-700 dark:text-gray-200">Active</label>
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
const { getService, updateService, createService } = useApi()

const loading = ref(false)
const isEdit = computed(() => !!route.params.id)

const form = ref({
  name: '',
  category: '',
  price: 0,
  duration: 60,
  description: '',
  isActive: true,
})

const loadService = async () => {
  if (isEdit.value && route.params.id) {
    try {
      const response = await getService(route.params.id as string)
      const service = response.data
      form.value = {
        name: service.name || '',
        category: service.category || '',
        price: service.price || 0,
        duration: service.duration || 60,
        description: service.description || '',
        isActive: service.isActive !== false,
      }
    } catch (error) {
      console.error('Failed to load service:', error)
    }
  }
}

const handleSubmit = async () => {
  loading.value = true
  try {
    if (isEdit.value && route.params.id) {
      await updateService(route.params.id as string, form.value)
    } else {
      await createService(form.value)
    }
    router.push('/services')
  } catch (error) {
    console.error('Failed to save service:', error)
  } finally {
    loading.value = false
  }
}

const goBack = () => {
  router.back()
}

onMounted(() => {
  loadService()
})
</script>

<style scoped>
</style>