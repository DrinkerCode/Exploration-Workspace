<template>
  <SectionPanel title="全局搜索" description="跨项目、任务、Issue、文档、实验、候选人、文件和提交统一搜索。">
    <form class="search-bar" @submit.prevent="runSearch">
      <input v-model="query" class="input" placeholder="输入关键词，例如 TASK-182、Atlas、RPT-024" />
      <button class="button" type="submit" :disabled="pending">搜索</button>
    </form>
    <DataTable :columns="columns" :rows="rows" id-key="key" />
  </SectionPanel>
</template>

<script setup lang="ts">
import { ref } from "vue";

import { fetchSearch } from "../api";
import DataTable from "../components/DataTable.vue";
import SectionPanel from "../components/SectionPanel.vue";

const query = ref("");
const pending = ref(false);
const rows = ref<any[]>([]);

const columns = [
  { key: "type", label: "类型" },
  { key: "label", label: "名称" },
  { key: "meta", label: "信息" }
];

async function runSearch() {
  if (!query.value.trim()) {
    rows.value = [];
    return;
  }
  pending.value = true;
  try {
    const result = await fetchSearch(query.value);
    rows.value = result.items;
  } finally {
    pending.value = false;
  }
}
</script>
