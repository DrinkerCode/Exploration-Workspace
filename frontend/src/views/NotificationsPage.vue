<template>
  <WorkspaceTable
    title="Notifications"
    description="统一查看任务、Issue、会议与论文相关提醒。"
    :columns="columns"
    dataset="notifications"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "category", label: "分类" },
  { key: "message", label: "内容" },
  { key: "entityType", label: "实体类型" },
  { key: "entityLabel", label: "实体" },
  { key: "isRead", label: "已读" }
];
</script>
