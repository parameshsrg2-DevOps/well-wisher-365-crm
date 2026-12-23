import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import api from '@/services/api';

const API_BASE = '/api/v1';

export const useQuoteStore = defineStore('quotes', () => {
  const items = ref<any[]>([]);
  const totalItems = computed(() => items.value.length);

  const fetchQuotes = async (params?: any) => {
    const response = await api.get(`${API_BASE}/quotes`, { params });
    items.value = response.data.items || response.data;
    return {
      quotes: response.data.items || response.data,
      pagination: response.data.pagination || {
        page: params?.page || 1,
        pageSize: params?.page_size || 20,
        total: response.data.total || items.value.length,
        totalPages: Math.ceil((response.data.total || items.value.length) / (params?.page_size || 20)),
      },
    };
  };

  const getQuote = async (id: string) => {
    const response = await api.get(`${API_BASE}/quotes/${id}`);
    return response.data;
  };

  const createQuote = async (data: any) => {
    const response = await api.post(`${API_BASE}/quotes`, data);
    items.value.unshift(response.data);
    return response.data;
  };

  const updateQuote = async (id: string, data: any) => {
    const response = await api.patch(`${API_BASE}/quotes/${id}`, data);
    const index = items.value.findIndex(q => q.id === id);
    if (index !== -1) {
      items.value[index] = response.data;
    }
    return response.data;
  };

  const deleteQuote = async (id: string) => {
    await api.delete(`${API_BASE}/quotes/${id}`);
    items.value = items.value.filter(q => q.id !== id);
  };

  const setQuotes = (quotes: any[]) => {
    items.value = quotes;
  };

  return {
    items,
    totalItems,
    fetchQuotes,
    getQuote,
    createQuote,
    updateQuote,
    deleteQuote,
    setQuotes,
  };
});