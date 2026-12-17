<template>
  <WorkspaceTable
    title="Cycle / Sprint"
    description="追踪周期目标、时间窗和当前状态"
    :columns="columns"
    dataset="cycles"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "cycleKey", label: "周期编号" },
  { key: "name", label: "周期" },
  { key: "goal", label: "目标" },
  { key: "project", label: "项目" },
  { key: "startDate", label: "开始日期" },
  { key: "endDate", label: "结束日期" },
  { key: "status", label: "状态" }
];
</script>
