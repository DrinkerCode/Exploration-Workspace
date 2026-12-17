<template>
  <WorkspaceTable
    title="Literature Library"
    description="沉淀项目相关论文、阅读状态和方法笔记。"
    :columns="columns"
    dataset="papers"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "paperKey", label: "论文编号" },
  { key: "title", label: "标题" },
  { key: "authors", label: "作者" },
  { key: "year", label: "年份" },
  { key: "venue", label: "会议 / 期刊" },
  { key: "status", label: "状态" },
  { key: "project", label: "项目" }
];
</script>
