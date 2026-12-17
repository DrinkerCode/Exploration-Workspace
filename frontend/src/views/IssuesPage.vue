<template>
  <WorkspaceTable
    title="Issue Tracking"
    description="记录 Bug、研究问题和基础设施风险"
    :columns="columns"
    dataset="issues"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "issueKey", label: "Issue" },
  { key: "title", label: "标题" },
  { key: "issueType", label: "类型" },
  { key: "status", label: "状态" },
  { key: "priority", label: "优先级" },
  { key: "project", label: "项目" },
  { key: "assignee", label: "负责人" }
];
</script>
