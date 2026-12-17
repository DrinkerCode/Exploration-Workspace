<template>
  <WorkspaceTable
    title="审计日志"
    description="记录创建、修改、上传与评审行为。"
    :columns="columns"
    dataset="auditLogs"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "actorName", label: "操作者" },
  { key: "action", label: "动作" },
  { key: "targetType", label: "对象类型" },
  { key: "targetLabel", label: "对象" },
  { key: "detail", label: "详情" },
  { key: "createdAt", label: "时间" }
];
</script>
