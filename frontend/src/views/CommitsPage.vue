<template>
  <WorkspaceTable
    title="提交记录"
    description="通过提交消息与任务 / Issue 编号建立关联。"
    :columns="columns"
    dataset="commits"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "commitSha", label: "Commit" },
  { key: "message", label: "消息" },
  { key: "authorName", label: "作者" },
  { key: "branch", label: "分支" },
  { key: "filesChanged", label: "改动文件" },
  { key: "project", label: "项目" },
  { key: "task", label: "任务" },
  { key: "issue", label: "Issue" }
];
</script>
