<template>
  <div v-if="loading" class="page-grid">
    <div class="state-block">正在加载招新评测数据...</div>
  </div>
  <div v-else-if="workspace" class="page-grid">
    <SectionPanel title="招新总览" description="批次、候选人、提交与面试的统一视图">
      <div class="stats-grid">
        <StatCard label="批次" :value="workspace.stats.batchCount" hint="当前招新批次" />
        <StatCard label="候选人" :value="workspace.stats.candidateCount" hint="进入流程的候选人" />
        <StatCard label="题目" :value="workspace.stats.questionCount" hint="题库中的题目" />
        <StatCard label="提交" :value="workspace.stats.submissionCount" hint="编程提交记录" />
      </div>
    </SectionPanel>

    <SectionPanel title="候选人工作台" description="点击候选人编号进入完整决策档案">
      <div class="candidate-grid">
        <RouterLink
          v-for="candidate in workspace.candidates"
          :key="candidate.id"
          class="candidate-card"
          :to="`/recruitment/candidates/${candidate.id}`"
        >
          <div class="candidate-card-head">
            <strong>{{ candidate.name }}</strong>
            <span class="status-chip muted">{{ candidate.candidateKey }}</span>
          </div>
          <div class="candidate-card-meta">{{ candidate.direction }} · {{ candidate.track }}</div>
          <div class="candidate-card-score">
            <span>测评 {{ candidate.assessmentScore }}</span>
            <span>完整性 {{ candidate.integrityRisk }}</span>
            <span>{{ candidate.recommendation }}</span>
          </div>
        </RouterLink>
      </div>
    </SectionPanel>

    <WorkspaceTable
      title="招新批次"
      description="批次时间窗、状态与赛道模式"
      :columns="batchColumns"
      dataset="batches"
    />
  </div>
</template>

<script setup lang="ts">
import { RouterLink } from "vue-router";

import StatCard from "../components/StatCard.vue";
import SectionPanel from "../components/SectionPanel.vue";
import { useWorkspace } from "../composables/useWorkspace";
import WorkspaceTable from "./WorkspaceTable.vue";

const { workspace, loading } = useWorkspace();

const batchColumns = [
  { key: "batchKey", label: "批次编号" },
  { key: "name", label: "名称" },
  { key: "season", label: "季节" },
  { key: "status", label: "状态" },
  { key: "trackMode", label: "赛道模式" },
  { key: "startsOn", label: "开始日期" },
  { key: "endsOn", label: "结束日期" }
];
</script>
