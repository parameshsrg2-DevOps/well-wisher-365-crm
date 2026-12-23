import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import api from '@/services/api';

const API_BASE = '/api/v1';

export const useServiceStore = defineStore('services', () => {
  const items = ref<any[]>([]);
  const totalItems = computed(() => items.value.length);

  const fetchServices = async (params?: any) => {
    const response = await api.get(`${API_BASE}/services`, { params });
    items.value = response.data.items || response.data;
    return {
      services: response.data.items || response.data,
      pagination: response.data.pagination || {
        page: params?.page || 1,
        pageSize: params?.page_size || 20,
        total: response.data.total || items.value.length,
        totalPages: Math.ceil((response.data.total || items.value.length) / (params?.page_size || 20)),
      },
    };
  };

  const getService = async (id: string) => {
    const response = await api.get(`${API_BASE}/services/${id}`);
    return response.data;
  };

  const createService = async (data: any) => {
    const response = await api.post(`${API_BASE}/services`, data);
    items.value.unshift(response.data);
    return response.data;
  };

  const updateService = async (id: string, data: any) => {
    const response = await api.patch(`${API_BASE}/services/${id}`, data);
    const index = items.value.findIndex(s => s.id === id);
    if (index !== -1) {
      items.value[index] = response.data;
    }
    return response.data;
  };

  const deleteService = async (id: string) => {
    await api.delete(`${API_BASE}/services/${id}`);
    items.value = items.value.filter(s => s.id !== id);
  };

  const setServices = (services: any[]) => {
    items.value = services;
  };

  return {
    items,
    totalItems,
    fetchServices,
    getService,
    createService,
    updateService,
    deleteService,
    setServices,
  };
});