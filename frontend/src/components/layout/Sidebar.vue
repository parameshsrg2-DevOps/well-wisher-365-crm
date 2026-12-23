<template>
  <aside class="hidden lg:block bg-white dark:bg-slate-900 border-r border-gray-200 dark:border-slate-700">
    <nav class="px-4 py-6">
      <!-- Logo -->
      <div class="mb-8 flex items-center gap-3">
        <div class="w-10 h-10 bg-primary rounded-lg flex items-center justify-center text-white font-bold text-xl">
          WW
        </div>
        <div>
          <h2 class="text-lg font-bold text-gray-900 dark:text-white">Well Wisher 365</h2>
          <p class="text-xs text-gray-500 dark:text-gray-400">Pest Control CRM</p>
        </div>
      </div>

      <!-- Navigation Links -->
      <div class="space-y-1">
        <router-link
          v-for="item in navigation"
          :key="item.name"
          :to="item.path"
          class="flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium transition-all duration-200"
          :class="isActiveRoute(item.path)
            ? 'bg-primary-50 dark:bg-primary-900/20 text-primary-600 dark:text-primary-400'
            : 'text-gray-600 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-slate-800'"
        >
          <component :is="item.icon" class="w-5 h-5" />
          <span>{{ item.label }}</span>
        </router-link>
      </div>

      <!-- Service Categories Section -->
      <div class="mt-8">
        <h3 class="px-3 text-xs font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider mb-2">
          Services
        </h3>
        <div class="space-y-1">
          <router-link
            v-for="service in services"
            :key="service.id"
            :to="service.path"
            class="flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium transition-all duration-200"
            :class="isActiveRoute(service.path)
              ? 'bg-primary-50 dark:bg-primary-900/20 text-primary-600 dark:text-primary-400'
              : 'text-gray-600 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-slate-800'"
          >
            <component :is="service.icon" class="w-5 h-5" />
            <span class="flex-1">{{ service.label }}</span>
          </router-link>
        </div>
      </div>

      <!-- CRM Sections -->
      <div class="mt-8">
        <h3 class="px-3 text-xs font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider mb-2">
          CRM
        </h3>
        <div class="space-y-1">
          <router-link
            v-for="crm in crmSections"
            :key="crm.name"
            :to="crm.path"
            class="flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium transition-all duration-200"
            :class="isActiveRoute(crm.path)
              ? 'bg-primary-50 dark:bg-primary-900/20 text-primary-600 dark:text-primary-400'
              : 'text-gray-600 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-slate-800'"
          >
            <component :is="crm.icon" class="w-5 h-5" />
            <span class="flex-1">{{ crm.label }}</span>
            <span v-if="crm.badge" class="ml-auto w-5 h-5 flex items-center justify-center rounded-full text-xs font-bold"
                  :class="crm.badgeClass">
              {{ crm.badge }}
            </span>
          </router-link>
        </div>
      </div>
    </nav>
  </aside>
</template>

<script setup lang="ts">
import { computed } from 'vue';
import { useRoute, ActivatedRoute } from 'vue-router';
import {
  HomeIcon,
  UserIcon,
  BuildingOfficeIcon,
  CalendarDaysIcon,
  ClipboardDocumentListIcon,
  ChartBarIcon,
  UsersIcon,
  WrenchIcon,
  CreditCardIcon,
  DocumentTextIcon,
  CubeIcon as BoxIcon,
  ServerIcon,
  CogIcon,
  AcademicCapIcon,
  SparklesIcon,
  DevicePhoneMobileIcon as SnowflakeIcon,
  ShoppingCartIcon,
  MusicalNoteIcon as CoffeeIcon,
  BuildingStorefrontIcon as HospitalIcon,
  BuildingLibraryIcon as FactoryIcon,
  ArchiveBoxIcon as BoxIconAlt,
} from '@heroicons/vue/24/outline';

const route = useRoute();
const activatedRoute = useRoute();

const isActiveRoute = (path: string) => {
  return route.path === path || route.path.startsWith(path);
};

const navigation = [
  { name: 'dashboard', label: 'Dashboard', path: '/dashboard', icon: HomeIcon },
  { name: 'profile', label: 'Profile', path: '/profile', icon: UserIcon },
  { name: 'settings', label: 'Settings', path: '/settings', icon: CogIcon },
];

const services = [
  { id: 'construction', label: 'Pre/Post Construction', path: '/services/construction', icon: BuildingOfficeIcon },
  { id: 'offices', label: 'Offices & Commercial', path: '/services/offices', icon: BuildingOfficeIcon },
  { id: 'warehouses', label: 'Warehouses & Storage', path: '/services/warehouses', icon: BoxIcon },
  { id: 'factories', label: 'Factories & Manufacturing', path: '/services/factories', icon: FactoryIcon },
  { id: 'hospitals', label: 'Hospitals & Healthcare', path: '/services/hospitals', icon: HospitalIcon },
  { id: 'schools', label: 'Schools & Education', path: '/services/schools', icon: AcademicCapIcon },
  { id: 'resorts', label: 'Resorts & Venues', path: '/services/resorts', icon: SparklesIcon },
  { id: 'cold-storage', label: 'Cold Storage', path: '/services/cold-storage', icon: SnowflakeIcon },
  { id: 'pharma', label: 'Pharmaceutical', path: '/services/pharma', icon: AcademicCapIcon },
  { id: 'malls', label: 'Shopping Malls', path: '/services/malls', icon: ShoppingCartIcon },
  { id: 'restaurants', label: 'Restaurants & Hotels', path: '/services/restaurants', icon: CoffeeIcon },
  { id: 'other', label: 'Other Sectors', path: '/services/other', icon: ChartBarIcon },
];

const crmSections = [
  {
    name: 'leads',
    label: 'Leads',
    path: '/leads',
    icon: ClipboardDocumentListIcon,
    badge: '12',
    badgeClass: 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900/20 dark:text-yellow-300'
  },
  {
    name: 'customers',
    label: 'Customers',
    path: '/customers',
    icon: UsersIcon
  },
  {
    name: 'services',
    label: 'Services',
    path: '/services',
    icon: WrenchIcon
  },
  {
    name: 'technicians',
    label: 'Technicians',
    path: '/technicians',
    icon: UserIcon
  },
  {
    name: 'quotes',
    label: 'Quotes',
    path: '/quotes',
    icon: DocumentTextIcon,
    badge: '5',
    badgeClass: 'bg-green-100 text-green-800 dark:bg-green-900/20 dark:text-green-300'
  },
  {
    name: 'invoices',
    label: 'Invoices',
    path: '/invoices',
    icon: CreditCardIcon,
    badge: '₹0',
    badgeClass: 'bg-blue-100 text-blue-800 dark:bg-blue-900/20 dark:text-blue-300'
  },
  {
    name: 'inventory',
    label: 'Inventory',
    path: '/inventory',
    icon: BoxIcon
  },
  {
    name: 'reports',
    label: 'Reports',
    path: '/reports',
    icon: ChartBarIcon
  },
];
</script>

<style scoped>
.text-primary-600 {
  color: #2563eb;
}
.text-primary-50 {
  color: #eff6ff;
}
.bg-primary-50 {
  background-color: #eff6ff;
}
.dark\:text-primary-400 {
  color: #93c5fd;
}
.dark\:bg-primary-900\/20 {
  background-color: rgba(59, 130, 246, 0.2);
}
</style>