<template>
  <WorkspaceTable
    title="题库"
    description="基础题、工程题、调试题和 AI 工程题统一查看。"
    :columns="columns"
    dataset="questions"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "questionKey", label: "题目编号" },
  { key: "title", label: "标题" },
  { key: "category", label: "分类" },
  { key: "difficulty", label: "难度" },
  { key: "track", label: "赛道" },
  { key: "timeLimitMinutes", label: "时限(分钟)" },
  { key: "batch", label: "批次" }
];
</script>
