<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-900 dark:text-white">
          {{ isEdit ? 'Edit Technician' : 'New Technician' }}
        </h1>
        <p class="text-gray-500 dark:text-gray-400">
          {{ isEdit ? 'Update technician details' : 'Add a new technician' }}
        </p>
      </div>
    </div>

    <!-- Form -->
    <div class="bg-white dark:bg-slate-800 rounded-lg shadow-sm p-6">
      <form @submit.prevent="handleSubmit" class="space-y-6">
        <!-- Personal Info -->
        <div>
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Personal Information</h3>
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
              <input v-model="form.email" type="email" id="email" required
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
            <div>
              <label for="phone" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Phone</label>
              <input v-model="form.phone" type="text" id="phone" required
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
          </div>
        </div>

        <!-- Qualifications -->
        <div>
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Qualifications</h3>
          <div class="grid grid-cols-1 gap-6 sm:grid-cols-2">
            <div>
              <label for="specialty" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Specialty</label>
              <select v-model="form.specialty" id="specialty" required
                      class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500">
                <option value="">Select specialty</option>
                <option value="cockroach">Cockroach Control</option>
                <option value="ants">Ant Control</option>
                <option value="termite">Termite Treatment</option>
                <option value="pest_identification">Pest Identification</option>
                <option value="extermination">Extermination</option>
              </select>
            </div>
            <div>
              <label for="experience" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Experience (years)</label>
              <input v-model="form.experience" type="number" id="experience" min="0" required
                     class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500" />
            </div>
          </div>
        </div>

        <!-- Employment -->
        <div>
          <h3 class="text-lg font-semibold text-gray-900 dark:text-white mb-4">Employment</h3>
          <div class="grid grid-cols-1 gap-6 sm:grid-cols-2">
            <div>
              <label for="employmentType" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Employment Type</label>
              <select v-model="form.employmentType" id="employmentType" required
                      class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500">
                <option value="full_time">Full Time</option>
                <option value="part_time">Part Time</option>
                <option value="contract">Contract</option>
                <option value="freelance">Freelance</option>
              </select>
            </div>
            <div>
              <label for="employmentStatus" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Status</label>
              <select v-model="form.status" id="employmentStatus" required
                      class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500">
                <option value="active">Active</option>
                <option value="inactive">Inactive</option>
                <option value="on_leave">On Leave</option>
              </select>
            </div>
          </div>
        </div>

        <!-- Skills/Certifications -->
        <div>
          <label for="certifications" class="block text-sm font-medium text-gray-700 dark:text-gray-200">Certifications</label>
          <input v-model="form.certifications" type="text" id="certifications"
                 class="mt-1 block w-full rounded-md border-gray-300 dark:border-slate-600 dark:bg-slate-700 dark:text-gray-200 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                 placeholder="e.g., Certified Pest Control Operator, IPM Specialist" />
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
const { getTechnician, updateTechnician, createTechnician } = useApi()

const loading = ref(false)
const isEdit = computed(() => !!route.params.id)

const form = ref({
  firstName: '',
  lastName: '',
  email: '',
  phone: '',
  specialty: '',
  experience: 0,
  employmentType: 'full_time',
  status: 'active',
  certifications: '',
})

const loadTechnician = async () => {
  if (isEdit.value && route.params.id) {
    try {
      const response = await getTechnician(route.params.id as string)
      const technician = response.data
      form.value = {
        firstName: technician.firstName || '',
        lastName: technician.lastName || '',
        email: technician.email || '',
        phone: technician.phone || '',
        specialty: technician.specialty || '',
        experience: technician.experience || 0,
        employmentType: technician.employmentType || 'full_time',
        status: technician.status || 'active',
        certifications: technician.certifications || '',
      }
    } catch (error) {
      console.error('Failed to load technician:', error)
    }
  }
}

const handleSubmit = async () => {
  loading.value = true
  try {
    if (isEdit.value && route.params.id) {
      await updateTechnician(route.params.id as string, form.value)
    } else {
      await createTechnician(form.value)
    }
    router.push('/technicians')
  } catch (error) {
    console.error('Failed to save technician:', error)
  } finally {
    loading.value = false
  }
}

const goBack = () => {
  router.back()
}

onMounted(() => {
  loadTechnician()
})
</script>

<style scoped>
</style>