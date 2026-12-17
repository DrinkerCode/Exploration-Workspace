<template>
  <div v-if="loading" class="state-block">正在加载权限与成员信息...</div>
  <div v-else-if="error" class="state-block error">{{ error }}</div>
  <div v-else class="page-grid">
    <SectionPanel title="权限矩阵" description="Workspace 级与 Project 级角色边界">
      <DataTable :columns="roleColumns" :rows="roles" id-key="role" />
    </SectionPanel>

    <SectionPanel title="成员管理" description="调整角色、研究方向与负载">
      <div class="admin-grid">
        <div v-for="member in members" :key="member.id" class="admin-card">
          <div class="admin-card-head">
            <strong>{{ member.name }}</strong>
            <span class="muted">{{ member.email }}</span>
          </div>
          <div class="admin-card-meta">{{ member.researchDirection }}</div>
          <div class="admin-form">
            <select v-model="member.role" class="input">
              <option v-for="role in roleNames" :key="role" :value="role">{{ role }}</option>
            </select>
            <input v-model="member.researchDirection" class="input" placeholder="研究方向" />
            <input v-model.number="member.workload" type="number" class="input" min="0" max="100" />
            <button class="button" @click="saveMember(member)">保存</button>
          </div>
        </div>
      </div>
    </SectionPanel>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref, watch } from "vue";

import { fetchAdminRoles, updateMember } from "../api";
import DataTable from "../components/DataTable.vue";
import SectionPanel from "../components/SectionPanel.vue";
import { useWorkspace } from "../composables/useWorkspace";

const { workspace } = useWorkspace();
const loading = ref(false);
const error = ref("");
const roles = ref<any[]>([]);
const roleNames = ref<string[]>([]);
const members = ref<any[]>([]);

const roleColumns = [
  { key: "role", label: "角色" },
  { key: "scope", label: "范围" },
  { key: "canManageMembers", label: "成员" },
  { key: "canManagePermissions", label: "权限" },
  { key: "canManageProjects", label: "项目" },
  { key: "canManageRecruitment", label: "招新" },
  { key: "canManageInfrastructure", label: "资源" },
  { key: "canManageKnowledge", label: "知识" },
  { key: "canRunAI", label: "AI" }
];

onMounted(async () => {
  loading.value = true;
  try {
    const [rolePayload] = await Promise.all([fetchAdminRoles()]);
    roles.value = rolePayload.items;
    roleNames.value = rolePayload.items.map((item: any) => item.role);
  } catch (err) {
    error.value = err instanceof Error ? err.message : "加载失败";
  } finally {
    loading.value = false;
  }
});

watch(
  workspace,
  (value) => {
    members.value = (value?.members ?? []).map((item: any) => ({ ...item }));
  },
  { immediate: true }
);

async function saveMember(member: any) {
  await updateMember(member.id, {
    role: member.role,
    researchDirection: member.researchDirection,
    workload: member.workload
  });
}
</script>
