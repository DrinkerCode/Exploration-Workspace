<template>
  <WorkspaceTable
    title="实验记录"
    description="统一记录数据集、模型、研究者与实验结果摘要。"
    :columns="columns"
    dataset="experiments"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "experimentKey", label: "实验编号" },
  { key: "name", label: "实验名称" },
  { key: "project", label: "项目" },
  { key: "researcher", label: "研究者" },
  { key: "datasetName", label: "数据集" },
  { key: "modelName", label: "模型" },
  { key: "status", label: "状态" }
];
</script>

