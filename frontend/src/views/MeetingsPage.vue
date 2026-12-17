<template>
  <WorkspaceTable
    title="Meetings"
    description="记录会议议程、结论和任务决策闭环。"
    :columns="columns"
    dataset="meetings"
  />
</template>

<script setup lang="ts">
import WorkspaceTable from "./WorkspaceTable.vue";

const columns = [
  { key: "meetingKey", label: "会议编号" },
  { key: "title", label: "主题" },
  { key: "meetingDate", label: "日期" },
  { key: "project", label: "项目" },
  { key: "organizer", label: "组织者" },
  { key: "decisions", label: "结论" }
];
</script>
