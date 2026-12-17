<template>
  <WorkspaceTable
    title="测评尝试"
    description="候选人作答开始、提交与耗时记录。"
    :columns="columns"
    dataset="attempts"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "attemptKey", label: "尝试编号" },
  { key: "candidate", label: "候选人" },
  { key: "question", label: "题目" },
  { key: "score", label: "分数" },
  { key: "status", label: "状态" },
  { key: "startedAt", label: "开始时间" },
  { key: "durationMinutes", label: "耗时" }
];
</script>
