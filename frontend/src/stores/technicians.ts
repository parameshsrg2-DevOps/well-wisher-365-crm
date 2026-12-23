import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import api from '@/services/api';

const API_BASE = '/api/v1';

export const useTechnicianStore = defineStore('technicians', () => {
  const items = ref<any[]>([]);
  const totalItems = computed(() => items.value.length);

  const fetchTechnicians = async (params?: any) => {
    const response = await api.get(`${API_BASE}/technicians`, { params });
    items.value = response.data.items || response.data;
    return {
      technicians: response.data.items || response.data,
      pagination: response.data.pagination || {
        page: params?.page || 1,
        pageSize: params?.page_size || 20,
        total: response.data.total || items.value.length,
        totalPages: Math.ceil((response.data.total || items.value.length) / (params?.page_size || 20)),
      },
    };
  };

  const getTechnician = async (id: string) => {
    const response = await api.get(`${API_BASE}/technicians/${id}`);
    return response.data;
  };

  const createTechnician = async (data: any) => {
    const response = await api.post(`${API_BASE}/technicians`, data);
    items.value.unshift(response.data);
    return response.data;
  };

  const updateTechnician = async (id: string, data: any) => {
    const response = await api.patch(`${API_BASE}/technicians/${id}`, data);
    const index = items.value.findIndex(i => i.id === id);
    if (index !== -1) {
      items.value[index] = response.data;
    }
    return response.data;
  };

  const deleteTechnician = async (id: string) => {
    await api.delete(`${API_BASE}/technicians/${id}`);
    items.value = items.value.filter(i => i.id !== id);
  };

  const setTechnicians = (technicians: any[]) => {
    items.value = technicians;
  };

  return {
    items,
    totalItems,
    fetchTechnicians,
    getTechnician,
    createTechnician,
    updateTechnician,
    deleteTechnician,
    setTechnicians,
  };
});