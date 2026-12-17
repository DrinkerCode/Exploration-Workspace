<template>
  <WorkspaceTable
    title="Onboarding"
    description="候选人转入工作室后的上手任务。"
    :columns="columns"
    dataset="onboardingTasks"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "onboardingKey", label: "编号" },
  { key: "title", label: "任务" },
  { key: "status", label: "状态" },
  { key: "owner", label: "负责人" },
  { key: "candidate", label: "候选人" },
  { key: "project", label: "项目" }
];
</script>
