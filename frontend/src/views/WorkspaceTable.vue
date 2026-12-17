<template>
  <div v-if="loading" class="state-block">正在加载数据...</div>
  <div v-else-if="error" class="state-block error">{{ error }}</div>
  <SectionPanel v-else-if="workspace" :title="title" :description="description">
    <DataTable :columns="columns" :rows="rows" id-key="id" />
  </SectionPanel>
</template>

<script setup lang="ts">
import { computed } from "vue";

import DataTable from "../components/DataTable.vue";
import SectionPanel from "../components/SectionPanel.vue";
import { useWorkspace } from "../composables/useWorkspace";

const props = defineProps<{
  title: string;
  description: string;
  columns: { key: string; label: string }[];
  dataset:
    | "projects"
    | "cycles"
    | "tasks"
    | "issues"
    | "experiments"
    | "datasets"
    | "models"
    | "papers"
    | "meetings"
    | "documents"
    | "notifications"
    | "batches"
    | "questions"
    | "attempts"
    | "submissions"
    | "integrityReports"
    | "interviews"
    | "repositories"
    | "commits"
    | "files"
    | "auditLogs"
    | "onboardingTasks"
    | "servers"
    | "gpus"
    | "gpuReservations"
    | "jobs"
    | "candidates";
}>();

const { workspace, loading, error } = useWorkspace();
const rows = computed(() => (workspace.value ? workspace.value[props.dataset] : []));
</script>
