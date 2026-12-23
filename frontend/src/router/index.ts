import { createRouter, createWebHistory } from 'vue-router';
import type { RouteRecordRaw } from 'vue-router';
import { useAuthStore } from '@/stores/auth';
import { storeToRefs } from 'pinia';

const routes: RouteRecordRaw[] = [
  // Auth routes
  {
    path: '/login',
    name: 'login',
    component: () => import('@/views/auth/LoginView.vue'),
    meta: { requiresGuest: true },
  },
  {
    path: '/register',
    name: 'register',
    component: () => import('@/views/auth/RegisterView.vue'),
    meta: { requiresGuest: true },
  },
  {
    path: '/forgot-password',
    name: 'forgot-password',
    component: () => import('@/views/auth/ForgotPasswordView.vue'),
    meta: { requiresGuest: true },
  },
  {
    path: '/reset-password/:token',
    name: 'reset-password',
    component: () => import('@/views/auth/ResetPasswordView.vue'),
    meta: { requiresGuest: true },
  },

  // Public routes
  {
    path: '/',
    name: 'dashboard',
    redirect: '/dashboard',
    meta: { requiresAuth: true },
  },

  // Dashboard and main views
  {
    path: '/dashboard',
    name: 'dashboard-main',
    component: () => import('@/views/dashboard/DashboardView.vue'),
    meta: { requiresAuth: true },
  },

  // Leads routes
  {
    path: '/leads',
    name: 'leads',
    component: () => import('@/views/leads/LeadsListView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/leads/:id',
    name: 'lead-detail',
    component: () => import('@/views/leads/LeadDetailView.vue'),
    meta: { requiresAuth: true },
    props: true,
  },

  // Customers routes
  {
    path: '/customers',
    name: 'customers',
    component: () => import('@/views/customers/CustomersListView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/customers/new',
    name: 'customer-new',
    component: () => import('@/views/customers/CustomerFormView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/customers/:id',
    name: 'customer-detail',
    component: () => import('@/views/customers/CustomerProfileView.vue'),
    meta: { requiresAuth: true },
    props: true,
  },
  {
    path: '/customers/:id/edit',
    name: 'customer-edit',
    component: () => import('@/views/customers/CustomerFormView.vue'),
    meta: { requiresAuth: true },
    props: true,
  },

  // Services routes
  {
    path: '/services',
    name: 'services',
    component: () => import('@/views/services/ServicesListView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/services/new',
    name: 'service-new',
    component: () => import('@/views/services/ServiceFormView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/services/:id',
    name: 'service-detail',
    component: () => import('@/views/services/ServiceDetailView.vue'),
    meta: { requiresAuth: true },
    props: true,
  },

  // Technicians routes
  {
    path: '/technicians',
    name: 'technicians',
    component: () => import('@/views/technicians/TechniciansListView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/technicians/new',
    name: 'technician-new',
    component: () => import('@/views/technicians/TechnicianFormView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/technicians/:id',
    name: 'technician-detail',
    component: () => import('@/views/technicians/TechnicianProfileView.vue'),
    meta: { requiresAuth: true },
    props: true,
  },

  // Quotes routes
  {
    path: '/quotes',
    name: 'quotes',
    component: () => import('@/views/quotes/QuotesListView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/quotes/new',
    name: 'quote-new',
    component: () => import('@/views/quotes/QuoteBuilderView.vue'),
    meta: { requiresAuth: true },
  },

  // Invoices routes
  {
    path: '/invoices',
    name: 'invoices',
    component: () => import('@/views/invoices/InvoicesListView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/invoices/new',
    name: 'invoice-new',
    component: () => import('@/views/invoices/InvoiceFormView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/invoices/:id',
    name: 'invoice-detail',
    component: () => import('@/views/invoices/InvoiceDetailView.vue'),
    meta: { requiresAuth: true },
    props: true,
  },

  // Reports routes
  {
    path: '/reports',
    name: 'reports',
    component: () => import('@/views/reports/ReportsDashboardView.vue'),
    meta: { requiresAuth: true },
  },

  // Settings routes
  {
    path: '/settings',
    name: 'settings',
    component: () => import('@/views/settings/SettingsView.vue'),
    meta: { requiresAuth: true },
  },
];

const router = createRouter({
  history: createWebHistory('/'),
  routes,
  scrollBehavior(to, from, savedPosition) {
    return savedPosition || { top: 0 };
  },
});

// Navigation guards
router.beforeEach(async (to, from) => {
  // Read token directly from localStorage to avoid Pinia store issues during SSR
  const token = localStorage.getItem('token');
  const isAuthenticated = !!token;

  // If trying to access a route that requires auth but not logged in
  if (to.meta.requiresAuth && !isAuthenticated) {
    return { name: 'login' };
  }

  // If trying to access guest-only routes (like login) but already logged in
  if (to.meta.requiresGuest && !to.name?.toString().includes('register') && isAuthenticated) {
    return { name: 'dashboard-main' };
  }
});

export default router;