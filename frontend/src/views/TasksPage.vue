<template>
  <WorkspaceTable
    title="任务管理"
    description="支持工程、研究、文档与招新任务统一跟踪。"
    :columns="columns"
    dataset="tasks"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "taskKey", label: "任务编号" },
  { key: "title", label: "标题" },
  { key: "project", label: "项目" },
  { key: "status", label: "状态" },
  { key: "priority", label: "优先级" },
  { key: "assignee", label: "负责人" },
  { key: "dueDate", label: "截止日期" }
];
</script>

