import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import api from '@/services/api';

const API_BASE = '/api/v1';

export const useInventoryStore = defineStore('inventory', () => {
  const items = ref<any[]>([]);
  const totalItems = computed(() => items.value.length);

  const fetchInventory = async (params?: any) => {
    const response = await api.get(`${API_BASE}/inventory`, { params });
    items.value = response.data.items || response.data;
    return {
      inventory: response.data.items || response.data,
      pagination: response.data.pagination || {
        page: params?.page || 1,
        pageSize: params?.page_size || 20,
        total: response.data.total || items.value.length,
        totalPages: Math.ceil((response.data.total || items.value.length) / (params?.page_size || 20)),
      },
    };
  };

  const getInventory = async (id: string) => {
    const response = await api.get(`${API_BASE}/inventory/${id}`);
    return response.data;
  };

  const createInventory = async (data: any) => {
    const response = await api.post(`${API_BASE}/inventory`, data);
    items.value.unshift(response.data);
    return response.data;
  };

  const updateInventory = async (id: string, data: any) => {
    const response = await api.patch(`${API_BASE}/inventory/${id}`, data);
    const index = items.value.findIndex(i => i.id === id);
    if (index !== -1) {
      items.value[index] = response.data;
    }
    return response.data;
  };

  const deleteInventory = async (id: string) => {
    await api.delete(`${API_BASE}/inventory/${id}`);
    items.value = items.value.filter(i => i.id !== id);
  };

  const setItems = (inventoryItems: any[]) => {
    items.value = inventoryItems;
  };

  return {
    items,
    totalItems,
    fetchInventory,
    getInventory,
    createInventory,
    updateInventory,
    deleteInventory,
    setItems,
  };
});