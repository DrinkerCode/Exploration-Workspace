<template>
  <WorkspaceTable
    title="招新批次"
    description="配置招新时间窗、赛道模式和批次状态。"
    :columns="columns"
    dataset="batches"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "batchKey", label: "批次编号" },
  { key: "name", label: "名称" },
  { key: "season", label: "季节" },
  { key: "status", label: "状态" },
  { key: "trackMode", label: "赛道模式" },
  { key: "startsOn", label: "开始日期" },
  { key: "endsOn", label: "结束日期" }
];
</script>
