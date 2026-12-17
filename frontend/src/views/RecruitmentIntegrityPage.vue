<template>
  <WorkspaceTable
    title="完整性报告"
    description="多信号完整性判断，不直接等同于作弊结论。"
    :columns="columns"
    dataset="integrityReports"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "reportKey", label: "报告编号" },
  { key: "candidate", label: "候选人" },
  { key: "riskLevel", label: "风险等级" },
  { key: "similarityScore", label: "相似度" },
  { key: "timelineStatus", label: "时间线" },
  { key: "debugScore", label: "调试能力" },
  { key: "explanationScore", label: "解释能力" },
  { key: "recommendation", label: "建议" }
];
</script>
