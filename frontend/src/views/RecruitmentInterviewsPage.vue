<template>
  <WorkspaceTable
    title="面试记录"
    description="查看面试安排、得分和录取决策。"
    :columns="columns"
    dataset="interviews"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "interviewKey", label: "面试编号" },
  { key: "candidate", label: "候选人" },
  { key: "interviewer", label: "面试官" },
  { key: "scheduledOn", label: "日期" },
  { key: "overallScore", label: "总分" },
  { key: "decision", label: "决策" },
  { key: "notes", label: "备注" }
];
</script>
