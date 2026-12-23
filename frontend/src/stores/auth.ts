import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import api from '@/services/api';
import axios from 'axios';
import { User } from '@/types';

// API base path for v1 endpoints
const API_BASE = '/api/v1';

export const useAuthStore = defineStore('auth', () => {
  const user = ref<User | null>(null);
  const token = ref<string | null>(localStorage.getItem('token') ?? null);
  const attemptedPath = ref<string | null>(null);
  const isAuthenticated = computed(() => !!token.value);

  const login = async (email: string, password: string) => {
    try {
      // Backend expects form data with 'username' and 'password' fields
      const formData = new URLSearchParams();
      formData.append('username', email);
      formData.append('password', password);

      const response = await api.post(`${API_BASE}/auth/login`, formData, {
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded',
        },
      });
      token.value = response.data.access_token as string;
      localStorage.setItem('token', token.value);
      await fetchUser();
      return response.data;
    } catch (error) {
      throw error;
    }
  };

  const logout = () => {
    user.value = null;
    token.value = null;
    localStorage.removeItem('token');
  };

  const register = async (data: any) => {
    const response = await api.post(`${API_BASE}/auth/register`, data);
    return response.data;
  };

  const refreshToken = async () => {
    const response = await api.post(`${API_BASE}/auth/refresh`, { refresh_token: token.value });
    token.value = response.data.access_token as string;
    localStorage.setItem('token', token.value);
    return response.data;
  };

  const forgotPassword = async (email: string) => {
    return await api.post(`${API_BASE}/auth/password-reset`, { email });
  };

  const resetPassword = async (token: string, password: string) => {
    return await api.post(`${API_BASE}/auth/password-reset/confirm`, { token, new_password: password });
  };

  const fetchUser = async () => {
    try {
      const response = await api.get(`${API_BASE}/auth/me`);
      user.value = response.data;
    } catch (error: any) {
      if (error.response?.status === 401) {
        logout();
      }
      throw error;
    }
  };

  const updateUser = async (data: Partial<User>) => {
    const response = await api.patch(`${API_BASE}/auth/me`, data);
    user.value = response.data;
    return response.data;
  };

  const changePassword = async (currentPassword: string, newPassword: string) => {
    return await api.post(`${API_BASE}/auth/password-change`, { current_password: currentPassword, new_password: newPassword });
  };

  return {
    user,
    token,
    attemptedPath,
    isAuthenticated,
    login,
    logout,
    register,
    refreshToken,
    forgotPassword,
    resetPassword,
    fetchUser,
    updateUser,
    changePassword,
  };
});