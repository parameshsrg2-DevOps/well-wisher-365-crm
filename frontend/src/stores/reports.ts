import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import api from '@/services/api';

const API_BASE = '/api/v1';

export const useReportStore = defineStore('reports', () => {
  const items = ref<any[]>([]);
  const totalItems = computed(() => items.value.length);

  const fetchReports = async (params?: any) => {
    const response = await api.get(`${API_BASE}/reports`, { params });
    items.value = response.data.items || response.data;
    return {
      reports: response.data.items || response.data,
      pagination: response.data.pagination || {
        page: params?.page || 1,
        pageSize: params?.page_size || 20,
        total: response.data.total || items.value.length,
        totalPages: Math.ceil((response.data.total || items.value.length) / (params?.page_size || 20)),
      },
    };
  };

  const getReport = async (id: string) => {
    const response = await api.get(`${API_BASE}/reports/${id}`);
    return response.data;
  };

  const createReport = async (data: any) => {
    const response = await api.post(`${API_BASE}/reports`, data);
    items.value.unshift(response.data);
    return response.data;
  };

  const updateReport = async (id: string, data: any) => {
    const response = await api.patch(`${API_BASE}/reports/${id}`, data);
    const index = items.value.findIndex(i => i.id === id);
    if (index !== -1) {
      items.value[index] = response.data;
    }
    return response.data;
  };

  const deleteReport = async (id: string) => {
    await api.delete(`${API_BASE}/reports/${id}`);
    items.value = items.value.filter(i => i.id !== id);
  };

  const setItems = (reports: any[]) => {
    items.value = reports;
  };

  return {
    items,
    totalItems,
    fetchReports,
    getReport,
    createReport,
    updateReport,
    deleteReport,
    setItems,
  };
});