import { onMounted, ref } from "vue";

import { fetchBootstrap } from "../api";
import type { DashboardData } from "../types";

const workspace = ref<DashboardData | null>(null);
const loading = ref(false);
const error = ref("");

export function useWorkspace() {
  async function load() {
    loading.value = true;
    error.value = "";
    try {
      workspace.value = await fetchBootstrap();
    } catch (err) {
      error.value = err instanceof Error ? err.message : "加载失败";
    } finally {
      loading.value = false;
    }
  }

  onMounted(load);

  return {
    workspace,
    loading,
    error,
    reload: load
  };
}

