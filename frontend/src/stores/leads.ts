import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import api from '@/services/api';
import { Lead } from '@/types';

const API_BASE = '/api/v1';

const calculatePercentChange = (current: number, baseline: number): number => {
  if (baseline === 0) return 100;
  return Math.round(((current - baseline) / baseline) * 100);
};

export const useLeadStore = defineStore('leads', () => {
  const leads = ref<Lead[]>([]);
  const totalLeads = computed(() => leads.value.length);
  const newLeads = computed(() => leads.value.filter(l => l.status === 'new').length);
  const leadsChange = computed(() => calculatePercentChange(totalLeads.value, 50));
  const newLeadsChange = computed(() => calculatePercentChange(newLeads.value, 10));

  const getLeadCountByStatus = (status: string) => {
    return leads.value.filter(l => l.status === status).length;
  };

  const countBySource = computed(() => {
    const counts: Record<string, number> = {};
    leads.value.forEach(lead => {
      counts[lead.source] = (counts[lead.source] || 0) + 1;
    });
    return counts;
  });

  const fetchLeads = async (params?: any) => {
    const response = await api.get(`${API_BASE}/leads`, { params });
    leads.value = response.data;
    return response.data;
  };

  const getLead = async (id: string) => {
    const response = await api.get(`${API_BASE}/leads/${id}`);
    return response.data;
  };

  const createLead = async (data: Partial<Lead>) => {
    const response = await api.post(`${API_BASE}/leads`, data);
    leads.value.unshift(response.data);
    return response.data;
  };

  const updateLead = async (id: string, data: Partial<Lead>) => {
    const response = await api.patch(`${API_BASE}/leads/${id}`, data);
    const index = leads.value.findIndex(l => l.id === id);
    if (index !== -1) {
      leads.value[index] = response.data;
    }
    return response.data;
  };

  const deleteLead = async (id: string) => {
    await api.delete(`${API_BASE}/leads/${id}`);
    leads.value = leads.value.filter(l => l.id !== id);
  };

  const convertLeadToCustomer = async (id: string) => {
    const response = await api.post(`${API_BASE}/leads/${id}/convert`);
    const index = leads.value.findIndex(l => l.id === id);
    if (index !== -1) {
      leads.value.splice(index, 1);
    }
    return response.data;
  };

  const assignLead = async (id: string, assignedTo: string) => {
    return await api.post(`${API_BASE}/leads/${id}/assign`, { assignedTo });
  };

  const bulkAssignLeads = async (leadIds: string[], assignedTo: string) => {
    return await api.post(`${API_BASE}/leads/bulk/assign`, { leadIds, assignedTo });
  };

  const updateLeadStatus = async (id: string, status: Lead['status'], notes?: string) => {
    return await api.patch(`${API_BASE}/leads/${id}`, { status, notes });
  };

  const setLeads = (leadsData: Lead[]) => {
    leads.value = leadsData;
  };

  return {
    leads,
    totalLeads,
    newLeads,
    leadsChange,
    newLeadsChange,
    getLeadCountByStatus,
    countBySource,
    fetchLeads,
    getLead,
    createLead,
    updateLead,
    deleteLead,
    convertLeadToCustomer,
    assignLead,
    bulkAssignLeads,
    updateLeadStatus,
    setLeads,
  };
});