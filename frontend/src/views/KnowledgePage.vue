<template>
  <WorkspaceTable
    title="知识与文档"
    description="项目文档、SOP、Wiki 与研究记录集中沉淀。"
    :columns="columns"
    dataset="documents"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "title", label: "标题" },
  { key: "kind", label: "类型" },
  { key: "project", label: "归属" },
  { key: "author", label: "作者" },
  { key: "status", label: "状态" },
  { key: "excerpt", label: "摘要" }
];
</script>

