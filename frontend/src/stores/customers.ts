import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import api from '@/services/api';
import { Customer } from '@/types';

const API_BASE = '/api/v1';

export const useCustomerStore = defineStore('customers', () => {
  const items = ref<Customer[]>([]);
  const totalItems = computed(() => items.value.length);

  const fetchCustomers = async (params?: any) => {
    const response = await api.get(`${API_BASE}/customers`, { params });
    items.value = response.data.items || response.data;
    return {
      customers: response.data.items || response.data,
      pagination: response.data.pagination || {
        page: params?.page || 1,
        pageSize: params?.page_size || 20,
        total: response.data.total || items.value.length,
        totalPages: Math.ceil((response.data.total || items.value.length) / (params?.page_size || 20)),
      },
    };
  };

  const getCustomer = async (id: string) => {
    const response = await api.get(`${API_BASE}/customers/${id}`);
    return response.data;
  };

  const createCustomer = async (data: Partial<Customer>) => {
    const response = await api.post(`${API_BASE}/customers`, data);
    items.value.unshift(response.data);
    return response.data;
  };

  const updateCustomer = async (id: string, data: Partial<Customer>) => {
    const response = await api.patch(`${API_BASE}/customers/${id}`, data);
    const index = items.value.findIndex(c => c.id === id);
    if (index !== -1) {
      items.value[index] = response.data;
    }
    return response.data;
  };

  const deleteCustomer = async (id: string) => {
    await api.delete(`${API_BASE}/customers/${id}`);
    items.value = items.value.filter(c => c.id !== id);
  };

  const setCustomers = (customers: Customer[]) => {
    items.value = customers;
  };

  return {
    items,
    totalItems,
    fetchCustomers,
    getCustomer,
    createCustomer,
    updateCustomer,
    deleteCustomer,
    setCustomers,
  };
});