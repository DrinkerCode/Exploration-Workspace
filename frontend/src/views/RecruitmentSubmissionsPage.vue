<template>
  <WorkspaceTable
    title="提交记录"
    description="查看语言、测试通过数和粘贴信号。"
    :columns="columns"
    dataset="submissions"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "submissionKey", label: "提交编号" },
  { key: "candidate", label: "候选人" },
  { key: "language", label: "语言" },
  { key: "result", label: "结果" },
  { key: "passedTests", label: "通过测试" },
  { key: "totalTests", label: "总测试数" },
  { key: "largePasteCount", label: "大段粘贴" }
];
</script>
