<template>
  <WorkspaceTable
    title="代码仓库"
    description="仓库、项目和负责人统一管理。"
    :columns="columns"
    dataset="repositories"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "repoKey", label: "仓库编号" },
  { key: "name", label: "名称" },
  { key: "provider", label: "平台" },
  { key: "defaultBranch", label: "默认分支" },
  { key: "project", label: "项目" },
  { key: "owner", label: "Owner" }
];
</script>
