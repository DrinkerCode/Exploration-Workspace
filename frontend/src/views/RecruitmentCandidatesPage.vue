<template>
  <WorkspaceTable
    title="候选人列表"
    description="候选人画像、完整性信号与录用建议"
    :columns="columns"
    dataset="candidates"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "candidateKey", label: "候选人编号" },
  { key: "name", label: "姓名" },
  { key: "direction", label: "方向" },
  { key: "track", label: "赛道" },
  { key: "stage", label: "阶段" },
  { key: "assessmentScore", label: "测评分" },
  { key: "integrityRisk", label: "风险" },
  { key: "recommendation", label: "建议" }
];
</script>
