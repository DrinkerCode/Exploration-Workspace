<template>
  <WorkspaceTable
    title="Model Registry"
    description="追踪模型版本、架构、指标和对应数据集。"
    :columns="columns"
    dataset="models"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "modelKey", label: "模型编号" },
  { key: "name", label: "名称" },
  { key: "version", label: "版本" },
  { key: "architecture", label: "架构" },
  { key: "parameters", label: "参数规模" },
  { key: "dataset", label: "训练数据集" },
  { key: "metrics", label: "指标" }
];
</script>
