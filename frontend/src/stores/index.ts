export * from './auth';
export * from './leads';
export * from './customers';
export * from './services';
export * from './technicians';
export * from './quotes';
export * from './invoices';
export * from './inventory';
export * from './reports';
export * from './ui';

import { useAuthStore } from './auth';
import { useLeadStore } from './leads';
import { useCustomerStore } from './customers';
import { useServiceStore } from './services';
import { useTechnicianStore } from './technicians';
import { useQuoteStore } from './quotes';
import { useInvoiceStore } from './invoices';
import { useInventoryStore } from './inventory';
import { useReportStore } from './reports';
import { useUiStore } from './ui';

export const useStore = () => ({
  auth: useAuthStore(),
  leads: useLeadStore(),
  customers: useCustomerStore(),
  services: useServiceStore(),
  technicians: useTechnicianStore(),
  quotes: useQuoteStore(),
  invoices: useInvoiceStore(),
  inventory: useInventoryStore(),
  reports: useReportStore(),
  ui: useUiStore(),
});