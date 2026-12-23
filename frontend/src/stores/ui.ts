import { defineStore } from 'pinia';
import { ref } from 'vue';

export const useUiStore = defineStore('ui', () => {
  const loading = ref<boolean>(false);
  const toast = ref<{ type: 'success' | 'error' | 'warning' | 'info'; message: string } | null>(null);
  const sidebarOpen = ref<boolean>(true);

  const setLoading = (value: boolean) => {
    loading.value = value;
  };

  const showToast = (options: {
    type: 'success' | 'error' | 'warning' | 'info';
    message: string;
    duration?: number;
  }) => {
    toast.value = options;
    setTimeout(() => {
      toast.value = null;
    }, options.duration ?? 5000);
  };

  const dismissToast = () => {
    toast.value = null;
  };

  const toggleSidebar = () => {
    sidebarOpen.value = !sidebarOpen.value;
  };

  return {
    loading,
    toast,
    setLoading,
    showToast,
    dismissToast,
    sidebarOpen,
    toggleSidebar,
  };
});