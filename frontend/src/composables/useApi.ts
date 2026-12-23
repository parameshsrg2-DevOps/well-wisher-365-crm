import api from '@/services/api';

/**
 * Creates an Axios instance with auth token injection handled by the services/api.ts interceptor.
 * This composable provides typed API functions for the dashboard and other views.
 */
export const useApi = () => {
  // Dashboard API functions - making requests to the backend
  const getDashboardStats = async (): Promise<{
    totalLeads: number;
    leadsChange: number;
    totalCustomers: number;
    customersChange: number;
    totalServices: number;
    servicesChange: number;
    totalRevenue: number;
    revenueChange: number;
  }> => {
    const response = await api.get('/dashboard/stats');
    return response.data;
  };

  const getRevenueData = async (period: string = '30'): Promise<{
    labels: string[];
    datasets: Array<{
      label: string;
      data: number[];
      borderColor: string;
      backgroundColor: string;
      tension: number;
    }>;
  }> => {
    const response = await api.get(`/dashboard/revenue?period=${period}`);
    return response.data;
  };

  const getLeadsPipeline = async (): Promise<Array<{
    status: string;
    label: string;
    count: number;
  }>> => {
    const response = await api.get('/leads/pipeline');
    return response.data;
  };

  const getRecentActivities = async (): Promise<Array<{
    id: number;
    type: 'service' | 'invoice';
    title: string;
    description: string;
    time_ago: string;
  }>> => {
    const response = await api.get('/activities/recent');
    return response.data;
  };

  // Leads API
  const getLeads = async (params?: any) => api.get<any[]>('/leads', { params });
  const getLead = async (id: string) => api.get<any>(`/leads/${id}`);
  const createLead = async (data: any) => api.post('/leads', data);
  const updateLead = async (id: string, data: any) => api.patch(`/leads/${id}`, data);
  const deleteLead = async (id: string) => api.delete(`/leads/${id}`);

  // Customers API
  const getCustomers = async (params?: any) => api.get<any[]>('/customers', { params });
  const getCustomer = async (id: string) => api.get<any>(`/customers/${id}`);
  const createCustomer = async (data: any) => api.post('/customers', data);
  const updateCustomer = async (id: string, data: any) => api.patch(`/customers/${id}`, data);
  const deleteCustomer = async (id: string) => api.delete(`/customers/${id}`);

  // Services API
  const getServices = async (params?: any) => api.get<any[]>('/services', { params });
  const getService = async (id: string) => api.get<any>(`/services/${id}`);
  const createService = async (data: any) => api.post('/services', data);
  const updateService = async (id: string, data: any) => api.patch(`/services/${id}`, data);
  const deleteService = async (id: string) => api.delete(`/services/${id}`);

  // Quotes API
  const getQuotes = async (params?: any) => api.get<any[]>('/quotes', { params });
  const getQuote = async (id: string) => api.get<any>(`/quotes/${id}`);
  const createQuote = async (data: any) => api.post('/quotes', data);
  const updateQuote = async (id: string, data: any) => api.patch(`/quotes/${id}`, data);
  const deleteQuote = async (id: string) => api.delete(`/quotes/${id}`);

  // Invoices API
  const getInvoices = async (params?: any) => api.get<any[]>('/invoices', { params });
  const getInvoice = async (id: string) => api.get<any>(`/invoices/${id}`);
  const createInvoice = async (data: any) => api.post('/invoices', data);
  const updateInvoice = async (id: string, data: any) => api.patch(`/invoices/${id}`, data);
  const deleteInvoice = async (id: string) => api.delete(`/invoices/${id}`);

  // Reports API
  const getReports = async (params?: any) => api.get<any[]>('/reports', { params });
  const getRevenueSummary = async (params?: any) => api.get<any>('/reports/revenue-summary');
  const getFinancialSummary = async (params?: any) => api.get<any>('/reports/financial-summary');

  return {
    getDashboardStats,
    getRevenueData,
    getLeadsPipeline,
    getRecentActivities,
    getLeads,
    getLead,
    createLead,
    updateLead,
    deleteLead,
    getCustomers,
    getCustomer,
    createCustomer,
    updateCustomer,
    deleteCustomer,
    getServices,
    getService,
    createService,
    updateService,
    deleteService,
    getQuotes,
    getQuote,
    createQuote,
    updateQuote,
    deleteQuote,
    getInvoices,
    getInvoice,
    createInvoice,
    updateInvoice,
    deleteInvoice,
    getReports,
    getRevenueSummary,
    getFinancialSummary,
  };
};