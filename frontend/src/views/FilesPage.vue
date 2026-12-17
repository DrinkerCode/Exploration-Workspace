<template>
  <WorkspaceTable
    title="文件中心"
    description="PDF、文档、日志和设计文件统一登记。"
    :columns="columns"
    dataset="files"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "fileKey", label: "文件编号" },
  { key: "name", label: "文件名" },
  { key: "fileType", label: "类型" },
  { key: "size", label: "大小" },
  { key: "version", label: "版本" },
  { key: "project", label: "项目" },
  { key: "relatedLabel", label: "关联对象" }
];
</script>
