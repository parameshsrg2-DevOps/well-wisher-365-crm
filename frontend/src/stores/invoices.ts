import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import api from '@/services/api';

const API_BASE = '/api/v1';

export const useInvoiceStore = defineStore('invoices', () => {
  const items = ref<any[]>([]);
  const totalItems = computed(() => items.value.length);

  const fetchInvoices = async (params?: any) => {
    const response = await api.get(`${API_BASE}/invoices`, { params });
    items.value = response.data.items || response.data;
    return {
      invoices: response.data.items || response.data,
      pagination: response.data.pagination || {
        page: params?.page || 1,
        pageSize: params?.page_size || 20,
        total: response.data.total || items.value.length,
        totalPages: Math.ceil((response.data.total || items.value.length) / (params?.page_size || 20)),
      },
    };
  };

  const getInvoice = async (id: string) => {
    const response = await api.get(`${API_BASE}/invoices/${id}`);
    return response.data;
  };

  const createInvoice = async (data: any) => {
    const response = await api.post(`${API_BASE}/invoices`, data);
    items.value.unshift(response.data);
    return response.data;
  };

  const updateInvoice = async (id: string, data: any) => {
    const response = await api.patch(`${API_BASE}/invoices/${id}`, data);
    const index = items.value.findIndex(i => i.id === id);
    if (index !== -1) {
      items.value[index] = response.data;
    }
    return response.data;
  };

  const deleteInvoice = async (id: string) => {
    await api.delete(`${API_BASE}/invoices/${id}`);
    items.value = items.value.filter(i => i.id !== id);
  };

  const setInvoices = (invoices: any[]) => {
    items.value = invoices;
  };

  return {
    items,
    totalItems,
    fetchInvoices,
    getInvoice,
    createInvoice,
    updateInvoice,
    deleteInvoice,
    setInvoices,
  };
});