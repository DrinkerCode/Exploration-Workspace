<template>
  <SectionPanel title="成员工作台" description="当前版本通过工作负载和研究方向展示团队状态。">
    <DataTable :columns="columns" :rows="rows" id-key="id" />
  </SectionPanel>
</template>

<script setup lang="ts">
import { computed } from "vue";

import DataTable from "../components/DataTable.vue";
import SectionPanel from "../components/SectionPanel.vue";
import { useWorkspace } from "../composables/useWorkspace";

const { workspace } = useWorkspace();

const columns = [
  { key: "name", label: "成员" },
  { key: "role", label: "角色" },
  { key: "researchDirection", label: "研究方向" },
  { key: "email", label: "邮箱" },
  { key: "workload", label: "工作负载" }
];

const rows = computed(() => workspace.value?.members ?? []);
</script>
