<template>
  <WorkspaceTable
    title="Dataset Registry"
    description="统一查看数据集版本、来源和项目归属。"
    :columns="columns"
    dataset="datasets"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "datasetKey", label: "数据集编号" },
  { key: "name", label: "名称" },
  { key: "version", label: "版本" },
  { key: "kind", label: "类型" },
  { key: "size", label: "规模" },
  { key: "project", label: "项目" },
  { key: "owner", label: "Owner" }
];
</script>
